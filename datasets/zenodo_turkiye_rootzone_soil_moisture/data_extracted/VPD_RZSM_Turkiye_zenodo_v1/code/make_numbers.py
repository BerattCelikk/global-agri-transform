r"""Build results\NUMBERS.csv and results\NUMBERS.md: a reference list of key quantities, each with its
exact source file and filter, protocol record, primary/supplementary status and an evidence tag.
Reads existing tables only (no new estimation). Usage: py scripts\make_numbers.py <project_root>
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1]); T = root / "results" / "tables"
rows = []
U = "m3/m3 per 0.1 kPa VPD anomaly"; US = "SD of outcome anomaly per SD of VPD anomaly"


def add(section, label, value, n, units, source, filt, protocol, status, tag, note=""):
    rows.append({"section": section, "label": label, "value": value, "n": n, "units": units, "source": source,
                 "filter": filt, "protocol": protocol, "status": status, "evidence": tag, "note": note})


f3 = lambda x: f"{x:+.5f}" if pd.notna(x) else "NA"
iqr = lambda s: f"{f3(s.median())} [IQR {f3(s.quantile(.25))}, {f3(s.quantile(.75))}]"
P_B1 = "batch-1 60-point list (data\\points_batch1.csv) + E1 definition B (coordinator brief 2026-11-28)"
P_CCI = "logs\\protocol_deviations.md (CCI spec 2026-11-28) + logs\\protocol_deviation_2026-11-29.md"
P_AB = "logs\\prereg_2026-11-29_climate_lc_and_cci_sample.md"
P_H6 = "logs\\prereg_2026-11-30_H6.md"

# ---------------- data / coverage ----------------
pts = pd.read_csv(root / "data" / "points_batch1.csv")
add("data", "batch-1 points", "60 (20 cropland, 20 forest, 20 grass_shrub)", 60, "points", "data\\points_batch1.csv",
    "all rows", P_B1, "primary", "descriptive only", "strata: WorldCover class x elevation tercile x longitude band")
add("data", "pilot sites", "6 (KONYA, HARRAN, TRAKYA cropland; YENICE, TOROS forest; ARDAHAN grass)", 6, "points",
    "data\\processed\\pilot\\pilot_qc_report.json", "all", "pilot brief 2026-11-28", "supplementary", "descriptive only")
st = json.loads((root / "logs" / "batch1_status.json").read_text())
add("data", "ERA5-Land hourly record per point", "1958-01-01 00:00 to 2024-12-31 23:00 UTC; 587,328 hours; 0 duplicates; 0 NaN",
    sum(1 for v in st.values() if v.get("rows") == 587328), "hours", "logs\\batch1_status.json", "rows, dup_times, n_nan per point",
    P_B1, "primary", "descriptive only", "13 variables; CDS returned the requested grid cell for all 60 points (coord_flag False)")
b1 = pd.read_csv(T / "batch1_dml_E1B.csv")
bp = b1[(b1.spec == "B_primary") & (b1.learner == "linear+lightgbm")]
for h in [2, 4]:
    add("data", f"weekly estimation rows, batch-1 B_primary h={h}", f"{int(bp[bp.h == h].n.median())}", 60, "weeks (median over points)",
        "results\\tables\\batch1_dml_E1B.csv", f"spec=B_primary, learner=linear+lightgbm, h={h}", P_B1, "primary", "descriptive only")
cc = pd.read_csv(T / "cci_coverage.csv")
add("data", "ESA CCI SM product", "COMBINED v09.2, daily 0.25 deg, 1978-11-01..2024-12-31 (16,863 days), CEDA", 66, "points",
    "logs\\cci_download.log", "END line", P_CCI, "primary", "descriptive only")
add("data", "CCI points without any valid data", ", ".join(cc[cc.low_n].point_id), int(cc.low_n.sum()), "points",
    "results\\tables\\cci_coverage.csv", "low_n == True", P_CCI, "primary", "descriptive only",
    "3 of the 5 sea-cell points recovered via the nearest-land deviation")
cc["wshare"] = cc.valid_weeks_1991_2024 / cc.weeks_1991_2024
for c, g in cc[~cc.low_n].groupby("lc_class"):
    add("data", f"CCI valid weeks 1991-2024, {c}", f"{int(g.valid_weeks_1991_2024.median())} of {int(g.weeks_1991_2024.median())} ({g.wshare.median():.2f})",
        len(g), "weeks (median over points)", "results\\tables\\cci_coverage.csv", f"lc_class={c}, low_n False", P_CCI, "primary", "descriptive only")
    add("data", f"CCI valid-day share by season 1991-2024, {c}",
        f"DJF {g.valid_DJF_1991_2024.median():.2f}, MAM {g.valid_MAM_1991_2024.median():.2f}, JJA {g.valid_JJA_1991_2024.median():.2f}, SON {g.valid_SON_1991_2024.median():.2f}",
        len(g), "share of days with flag == 0 (median)", "results\\tables\\cci_coverage.csv", f"lc_class={c}", P_CCI, "primary", "descriptive only")
cells = pd.read_csv(root / "data" / "processed" / "cci" / "cci_cells.csv")
add("data", "distance ERA5-Land point to CCI cell centre", f"median {cells.dist_km.median():.1f} km (range {cells.dist_km.min():.1f}-{cells.dist_km.max():.1f})",
    len(cells), "km", "data\\processed\\cci\\cci_cells.csv", "all 66", P_CCI, "primary", "descriptive only")

# ---------------- synthetic validation ----------------
# results\diagnostics\synthetic_future_forcing_v2_summary.csv: copied from the coordinator project on 2026-11-30
# (SHA256 2f523bb9...6821eb); 12 replications; model units; truth = true pulse effect
syn = pd.read_csv(root / "results" / "diagnostics" / "synthetic_future_forcing_v2_summary.csv")
for r in syn[syn.spec.isin(["B_weekly", "original"])].itertuples():
    add("synthetic", f"synthetic h={r.h}, {r.spec}, {r.learner}: mean estimate / bias / 95% CI coverage",
        f"{r.mean_theta:+.4f} / {r.bias:+.4f} / {r.coverage:.2f} (truth {r.truth:+.4f})", 12, "model units; n = replications",
        "results\\diagnostics\\synthetic_future_forcing_v2_summary.csv (copied from coordinator project)",
        f"h={r.h}, spec={r.spec}, learner={r.learner}", "logs\\protocol_deviations.md (E1 definition B decision)", "primary",
        "strong (synthetic benchmark)" if r.spec == "B_weekly" else "descriptive only",
        f"emp SD {r.emp_sd:.4f}, mean SE {r.mean_se:.4f}; coverage from 12 replications is coarse")

# ---------------- pilot naive vs B ----------------
pe = pd.read_csv(T / "pilot_dml_E1B.csv")
pv = pe.pivot_table(index=["site", "h_weeks", "learner"], columns="spec", values=["theta", "p_value"]).reset_index()
flip = pv[(pv[("theta", "original")] > 0) & (pv[("p_value", "original")] < 0.05) & (pv[("theta", "B_primary")] < 0)]
add("pilot", "pilot fits with significant positive theta in original design that turn negative under B",
    f"{len(flip)} of {len(pv)} pilot fits (6 sites x 5 horizons x 2 learners): " + "; ".join(f"{a} h{b} {c}" for a, b, c in zip(flip[("site", "")], flip[("h_weeks", "")], flip[("learner", "")])),
    len(pv), "fits", "results\\tables\\pilot_dml_E1B.csv", "spec original vs B_primary", "E1 definition B (2026-11-28)", "supplementary",
    "descriptive only", "6 sites; motivates definition B; not a test")
for site, h in [("TRAKYA_CROP_p0", 4), ("YENICE_FOREST_p0", 4)]:
    r = pe[(pe.site == site) & (pe.h_weeks == h) & (pe.learner == "linear+lightgbm")].set_index("spec")
    add("pilot", f"{site} h={h} linear+lightgbm: original -> A -> B", f"{f3(r.at['original','theta'])} (p={r.at['original','p_value']:.3f}) -> {f3(r.at['A_no_future_VPD','theta'])} -> {f3(r.at['B_primary','theta'])} (p={r.at['B_primary','p_value']:.4f})",
        int(r.at["B_primary", "n"]), U, "results\\tables\\pilot_dml_E1B.csv", f"site={site}, h_weeks={h}, learner=linear+lightgbm", "E1 definition B (2026-11-28)",
        "supplementary", "descriptive only")
b1o = b1[b1.learner == "linear+lightgbm"].pivot_table(index=["point_id", "h"], columns="spec", values="theta").reset_index()
for h in [2, 4, 8, 12]:
    d = b1o[b1o.h == h]
    add("pilot", f"batch-1: points positive under original but negative under B, h={h}",
        f"{int(((d.original > 0) & (d.B_primary < 0)).sum())} of 60 (original positive: {int((d.original > 0).sum())}; B positive: {int((d.B_primary > 0).sum())})",
        60, "points", "results\\tables\\batch1_dml_E1B.csv", f"learner=linear+lightgbm, h={h}, spec original vs B_primary", P_B1, "supplementary", "descriptive only")

# ---------------- batch-1 main effects ----------------
ci = pd.read_csv(T / "climate_lc_model_inputs.csv")
for h in [1, 2, 4, 8, 12]:
    for c in ["all", "cropland", "forest", "grass_shrub"]:
        d = bp[bp.h == h] if c == "all" else bp[(bp.h == h) & (bp.lc_class == c)]
        s = ci[ci.h == h] if c == "all" else ci[(ci.h == h) & (ci.lc_class == c)]
        neg, sig = (d.theta < 0).mean(), (d.p_value < 0.05).mean()
        tag = "strong (within ERA5-Land)" if (neg >= 0.8 and sig >= 0.5) else ("weak" if neg >= 0.6 else "not supported")
        add("batch1", f"B_primary linear+lightgbm, h={h}, {c}: theta", iqr(d.theta), len(d), U, "results\\tables\\batch1_dml_E1B.csv",
            f"spec=B_primary, learner=linear+lightgbm, h={h}" + ("" if c == "all" else f", lc_class={c}"), P_B1,
            "primary" if h in (2, 4) else "supplementary", tag, f"share negative {neg:.2f}; share p<0.05 {sig:.2f} (per-point HAC p, unadjusted)")
        add("batch1", f"B_primary linear+lightgbm, h={h}, {c}: standardised effect", iqr(s.std_effect), len(s), US, "results\\tables\\climate_lc_model_inputs.csv",
            f"h={h}" + ("" if c == "all" else f", lc_class={c}"), P_B1, "primary" if h in (2, 4) else "supplementary", "descriptive only",
            "SDs on the estimation rows of each fit")
ben = b1[(b1.spec == "B_primary")].pivot_table(index=["point_id", "h"], columns="learner", values="theta").reset_index()
for h in [1, 2, 4, 8, 12]:
    d = ben[ben.h == h]
    agree = (np.sign(d["linear+lightgbm"]) == np.sign(d["elastic_net"])).mean()
    add("agreement", f"sign agreement linear+lightgbm vs elastic_net, B_primary, h={h}", f"{agree:.2f}", 60, "share of points",
        "results\\tables\\batch1_dml_E1B.csv", f"spec=B_primary, h={h}", P_B1, "supplementary", "descriptive only",
        f"medians: lgbm {f3(d['linear+lightgbm'].median())}, elastic_net {f3(d['elastic_net'].median())}")
    d2 = b1o[b1o.h == h]
    add("agreement", f"sign agreement B_primary vs original, linear+lightgbm, h={h}", f"{(np.sign(d2.B_primary) == np.sign(d2.original)).mean():.2f}", 60,
        "share of points", "results\\tables\\batch1_dml_E1B.csv", f"learner=linear+lightgbm, h={h}", P_B1, "supplementary", "descriptive only")

# ---------------- climate / land-cover model ----------------
cm = pd.read_csv(T / "climate_lc_model.csv")
for h in [2, 4, 8, 12, 1]:
    for model in ["lc_only", "lc_plus_climate"]:
        w = cm[(cm.h == h) & (cm.model == model) & (cm.estimator == "WLS")]
        o = cm[(cm.h == h) & (cm.model == model) & (cm.estimator == "OLS")].set_index("term")
        add("climate_lc", f"{model} h={h}: R2 (WLS / OLS)", f"{w.r2.iloc[0]:.2f} / {o.r2.iloc[0]:.2f}", 60, "R2", "results\\tables\\climate_lc_model.csv",
            f"h={h}, model={model}", P_AB, "primary" if h in (2, 4) else "supplementary", "descriptive only")
        for r in w[w.term != "Intercept"].itertuples():
            po = o.at[r.term, "p_value"]; same = np.sign(o.at[r.term, "coef"]) == np.sign(r.coef)
            tag = "strong" if (r.p_value < 0.05 and po < 0.05 and same) else ("weak" if (r.p_value < 0.05 or po < 0.05) else "not supported")
            if h not in (2, 4) and tag == "strong":
                tag = "weak (supplementary h)"
            add("climate_lc", f"{model} h={h}: {r.term} (WLS)", f"{f3(r.coef)} [95% CI {f3(r.ci_low)}, {f3(r.ci_high)}], p={r.p_value:.4f}", 60,
                US + (" per 1 SD across points" if r.term.startswith("z_") else " vs cropland"), "results\\tables\\climate_lc_model.csv",
                f"h={h}, model={model}, estimator=WLS, term={r.term}", P_AB, "primary" if h in (2, 4) else "supplementary", tag,
                f"OLS: {f3(o.at[r.term,'coef'])}, p={po:.4f}; HC3 SEs; points spatially dependent")
inp = ci.drop_duplicates("point_id")
add("climate_lc", "correlation mean_P vs mean_RZSM across points", f"{inp.mean_P.corr(inp.mean_RZSM):.2f}", 60, "Pearson r",
    "results\\tables\\climate_lc_model_inputs.csv", "one row per point", P_AB, "supplementary", "descriptive only", "collinearity: their separate coefficients are unstable")

# ---------------- CCI ----------------
cd = pd.read_csv(T / "cci_dml_E1B.csv")
cp = cd[(cd.spec == "B_primary") & (cd.learner == "linear+lightgbm")]
for src in ["CCI", "ERA5L_SM1", "ERA5L_RZSM"]:
    for h in [2, 4]:
        for c in ["cropland", "forest", "grass_shrub"]:
            d = cp[(cp.outcome_source == src) & (cp.h == h) & (cp.lc_class == c)]
            neg, sig = (d.theta < 0).mean(), (d.p_value < 0.05).mean()
            tag = "strong (within data source)" if (neg >= 0.8 and sig >= 0.5) else ("weak" if neg >= 0.6 else "not supported")
            add("cci", f"{src}, CCI weeks, B_primary lgbm, h={h}, {c}: theta", iqr(d.theta), len(d), U, "results\\tables\\cci_dml_E1B.csv",
                f"outcome_source={src}, spec=B_primary, learner=linear+lightgbm, h={h}, lc_class={c} (64 points incl. 3 deviation points)",
                P_CCI, "primary", tag, f"median std effect {f3(d.std_effect.median())}; share negative {neg:.2f}; share p<0.05 {sig:.2f}")
for h in [2, 4]:
    p = cp[cp.h == h].pivot(index="point_id", columns="outcome_source", values="theta")
    add("cci", f"Spearman across points, theta CCI vs ERA5L_SM1, h={h}", f"{p.CCI.corr(p.ERA5L_SM1, method='spearman'):.3f}", int(p.dropna().shape[0]),
        "rho", "results\\tables\\cci_dml_E1B.csv", f"B_primary, linear+lightgbm, h={h}", P_CCI, "primary", "not supported" if abs(p.CCI.corr(p.ERA5L_SM1, method='spearman')) < 0.3 else "weak",
        "agreement between satellite and model point estimates")
    q = cp[(cp.h == h) & ~cp.deviation_point].pivot(index="point_id", columns="outcome_source", values="theta")
    add("cci", f"Spearman theta CCI vs ERA5L_SM1, h={h}, 61 pre-registered points only", f"{q.CCI.corr(q.ERA5L_SM1, method='spearman'):.3f}", int(q.dropna().shape[0]),
        "rho", "results\\tables\\cci_dml_E1B.csv", f"deviation_point False, B_primary, lgbm, h={h}", P_CCI, "primary", "descriptive only")
sc = pd.read_csv(T / "cci_sample_check.csv")
sp = sc[(sc.spec == "B_primary") & (sc.learner == "linear+lightgbm")]
W = sp.pivot_table(index=["point_id", "lc_class", "outcome_source", "h"], columns="sample", values="theta").reset_index()
W["d"] = W.all_weeks - W.cci_weeks
for src in ["ERA5L_SM1", "ERA5L_RZSM"]:
    for h in [2, 4]:
        d = W[(W.outcome_source == src) & (W.h == h)]
        add("cci_sample", f"{src}, h={h}: theta all weeks minus CCI weeks (paired)", iqr(d.d), len(d), U, "results\\tables\\cci_sample_check.csv",
            f"outcome_source={src}, B_primary, lgbm, h={h}", P_AB, "primary", "descriptive only",
            f"median theta all weeks {f3(d.all_weeks.median())}, CCI weeks {f3(d.cci_weeks.median())}")

# ---------------- H6 ----------------
hs = pd.read_csv(T / "H6_summary.csv")
for r in hs[hs.primary].itertuples():
    qs = [r.q_sign, r.q_wilcoxon, r.q_pooled]; k = sum(q < 0.05 for q in qs)
    tag = "strong" if k == 3 else ("weak" if k >= 1 else "not supported")
    add("H6", f"H6 primary h={r.h}, {r.group}: delta theta (recent - hist)", iqr(pd.Series([r.median])) .split(" [")[0] + f" [IQR {f3(r.q25)}, {f3(r.q75)}]",
        r.n_points, U + "; positive = less negative recently", "results\\tables\\H6_summary.csv", f"primary True, h={r.h}, group={r.group}", P_H6, "primary", tag,
        f"theta hist {f3(r.median_theta_hist)} -> recent {f3(r.median_theta_recent)}; share delta<0 {r.share_lt0:.2f}; q sign {r.q_sign:.4f}, q Wilcoxon {r.q_wilcoxon:.4f}, pooled {f3(r.pooled)}+/-{r.pooled_se:.5f} q {r.q_pooled:.4f}; BH over 24 tests; spatial dependence makes these optimistic")
for r in hs[(~hs.primary) & (hs.group == "all")].itertuples():
    add("H6", f"H6 supplementary {r.metric}, h={r.h}, {r.learner}, all", f"{f3(r.median)} [IQR {f3(r.q25)}, {f3(r.q75)}]", r.n_points,
        U if r.metric == "delta_theta" else US, "results\\tables\\H6_summary.csv", f"metric={r.metric}, h={r.h}, learner={r.learner}, group=all", P_H6,
        "supplementary", "descriptive only", f"share delta<0 {r.share_lt0:.2f}; p sign {r.p_sign:.4f}; p pooled {r.p_pooled:.4f} (unadjusted)")
vc = pd.read_csv(T / "H6_vpd_change.csv")
for c, g in [("all", vc)] + list(vc.groupby("lc_class")):
    add("H6", f"VPD change recent - hist, {c}", f"mean VPD {f3(g.d_mean_vpd_abs.median())} kPa; SD of weekly VPD anomaly {f3(g.d_sd_vpd_anom.median())} kPa",
        len(g), "kPa (median over points)", "results\\tables\\H6_vpd_change.csv", "" if c == "all" else f"lc_class={c}", P_H6, "primary", "descriptive only",
        "a change in theta per 0.1 kPa can partly reflect the changed VPD distribution")

# ---------------- post hoc (exploratory): sensitivity + practical magnitude (added 2026-11-30) ----------------
P_PH = "logs\\prereg_2026-11-30_sensitivity_magnitude.md (post hoc, exploratory)"
if (T / "sens_ch_summary.csv").exists():
    sc = pd.read_csv(T / "sens_ch_summary.csv")
    for r in sc[sc["class"] == "all"].itertuples():
        add("sensitivity", f"Cinelli-Hazlett h={r.h}, {r.learner}: RV and RV_alpha (median, min)",
            f"RV {r.RV_median:.3f} (min {r.RV_min:.3f}); RV_alpha {r.RV_alpha_median:.3f} (min {r.RV_alpha_min:.3f}); partial R2 Y~D|X {r.R2yd_median:.4f}",
            r.n_sites, "partial R2", "results\\tables\\sens_ch_summary.csv", f"h={r.h}, learner={r.learner}, class=all", P_PH, "supplementary",
            "descriptive only", f"significant sites {r.n_significant}/{r.n_sites}; df = n-1 approximation")
        for bm in ["P_t", "RZSM_lag1"]:
            add("sensitivity", f"Cinelli-Hazlett h={r.h}, {r.learner}: sites overturned by confounder k x {bm}",
                "; ".join(f"k={k}: sign {getattr(r, f'{bm}_k{k}_sign_overturned')}, significance {getattr(r, f'{bm}_k{k}_sig_overturned')}" for k in (1, 2, 3)),
                r.n_sites, "sites", "results\\tables\\sens_ch_summary.csv", f"h={r.h}, learner={r.learner}, benchmark={bm}", P_PH, "supplementary",
                "descriptive only", f"benchmark median partial R2: with VPD {getattr(r, f'R2_D_{bm}_median'):.4f}, with RZSM {getattr(r, f'R2_Y_{bm}_median'):.4f}")
if (T / "practical_magnitude_summary.csv").exists():
    pm = pd.read_csv(T / "practical_magnitude_summary.csv")
    LAB = {"B1_h2_mm_per_0p1kPa": ("mm per 0.1 kPa, h=2", "mm (0-100 cm)"), "B1_h4_mm_per_0p1kPa": ("mm per 0.1 kPa, h=4", "mm (0-100 cm)"),
           "B1_h2_mm_per_1sdVPD": ("mm per 1 SD weekly VPD anomaly, h=2", "mm"), "B1_h4_mm_per_1sdVPD": ("mm per 1 SD weekly VPD anomaly, h=4", "mm"),
           "B2_A90_kPa": ("A90: 90th pct JJA mean VPD anomaly", "kPa"), "B2_C_mm": ("sustained A90 for 13 weeks: end-of-August RZSM change", "mm"),
           "B2_C_frac_sd_endaug": ("sustained A90: change / interannual SD of end-of-August RZSM anomaly", "ratio"),
           "B3_jja_mean_vpd_anom_kPa": ("driest summer: JJA mean VPD anomaly", "kPa"), "B3_C_mm": ("driest summer: VPD-attributable end-of-August change", "mm"),
           "B3_obs_mm": ("driest summer: observed end-of-August RZSM anomaly", "mm"), "B3_ratio_C_obs": ("driest summer: attributable / observed", "ratio")}
    for (q, (lab, unit)) in LAB.items():
        for cls in ["all", "cropland", "forest", "grass_shrub"]:
            r = pm[(pm.quantity == q) & (pm["class"] == cls)]
            if r.empty:
                continue
            r = r.iloc[0]
            add("magnitude", f"{lab}, {cls}", f"{r['median']:+.4g} [IQR {r.q25:+.4g}, {r.q75:+.4g}]", int(r.n), unit,
                "results\\tables\\practical_magnitude_summary.csv", f"quantity={q}, class={cls}", P_PH, "supplementary", "descriptive only",
                "illustrative; linear superposition of pulse effects assumed (B2, B3)")

N = pd.DataFrame(rows); N.insert(0, "id", [f"N{i:03d}" for i in range(1, len(N) + 1)])
N.to_csv(root / "results" / "NUMBERS.csv", index=False, encoding="utf-8")
md = ["# NUMBERS — reference list of key quantities (not manuscript text)", "",
      "Generated by scripts\\make_numbers.py from the result tables (no new estimation). Every entry gives the exact source file",
      "and filter. Units: theta in m³/m³ per 0.1 kPa VPD anomaly; standardised effect = SD of outcome anomaly per SD of VPD anomaly.",
      "", "Evidence tags (mechanical rules, not judgements of importance):",
      "- batch-1 / CCI effect rows: **strong (within data source)** = share of points negative ≥ 0.8 and share with p<0.05 ≥ 0.5;",
      "  **weak** = share negative ≥ 0.6; **not supported** = otherwise. Per-point p-values are unadjusted.",
      "- climate/land-cover coefficients: **strong** = p<0.05 in WLS and OLS with the same sign (primary h only); **weak** = p<0.05 in one",
      "  of them, or a supplementary h; **not supported** = neither.",
      "- H6 primary: **strong** = all three tests q<0.05 (BH over 24); **weak** = 1–2 tests; **not supported** = none.",
      "- **descriptive only** = counts, coverage, medians without a test. Spearman |rho| < 0.3 between CCI and model = not supported.",
      "- All cross-point tests treat points as independent; neighbouring points share weather, so they are optimistic.", ""]
for sec, g in N.groupby("section", sort=False):
    md += [f"## {sec}", "", "| id | label | value | n | units | evidence | status | source / filter | protocol | note |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in g.itertuples():
        md.append(f"| {r.id} | {r.label} | {r.value} | {'' if pd.isna(r.n) else int(r.n)} | {r.units} | {r.evidence} | {r.status} | {r.source} — {r.filter} | {r.protocol} | {r.note} |")
    md.append("")
(root / "results" / "NUMBERS.md").write_text("\n".join(md), encoding="utf-8")
print(len(N), "entries"); print(N.groupby(["section", "evidence"]).size().to_string())
