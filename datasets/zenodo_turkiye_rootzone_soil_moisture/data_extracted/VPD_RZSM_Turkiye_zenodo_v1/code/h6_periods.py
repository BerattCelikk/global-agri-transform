r"""H6 period comparison, spec logs\prereg_2026-11-30_H6.md.

Usage: py scripts\h6_periods.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

root = Path(sys.argv[1])
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; HORIZONS = [1, 2, 4, 8, 12]
FUT = ["P", "SSRD", "WS", "VPD"]; LEARNERS = ["linear+lightgbm", "elastic_net"]
PERIODS = {"hist": ("1965-01-01", "1994-12-31"), "recent": ("1995-01-01", "2024-12-31")}
T = root / "results" / "tables"
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")

SUMMARY_ONLY = "--summary-only" in sys.argv   # reuse saved fits (deterministic) and redo the summary
rows, vpd_rows = [], []
for pid in pts.index:
    if SUMMARY_ONLY:
        W = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet")
        for per, (a, b) in PERIODS.items():
            w = W.loc[a:b]
            vpd_rows.append({"point_id": pid, "period": per, "sd_vpd_anom": w["VPD"].std(), "mean_vpd_abs": w["VPD_abs"].mean()})
        continue
    W = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet")
    for per, (a, b) in PERIODS.items():
        w = W.loc[a:b]
        vpd_rows.append({"point_id": pid, "period": per, "sd_vpd_anom": w["VPD"].std(), "mean_vpd_abs": w["VPD_abs"].mean()})
        for hh in HORIZONS:
            base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
            fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in FUT for k in range(1, hh + 1)}, index=w.index)
            des = base.join(fut).dropna()
            folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
            f = (des["D"].std() / 0.1) / des["Y"].std()
            for ln in LEARNERS:
                e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                rows.append({"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "stratum": pts.at[pid, "stratum"],
                             "period": per, "h": hh, "learner": ln, "spec": "B_primary",
                             **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n", "oof_r2_outcome", "oof_r2_treatment"]},
                             "std_effect": e["theta"] * f, "se_std": e["se_hac"] * f})
    print(pid, "done", flush=True)

if SUMMARY_ONLY:
    R = pd.read_csv(T / "H6_period_dml.csv")
else:
    R = pd.DataFrame(rows); R.to_csv(T / "H6_period_dml.csv", index=False)
V = pd.DataFrame(vpd_rows).pivot(index="point_id", columns="period")
V.columns = [f"{a}_{b}" for a, b in V.columns]
V["d_sd_vpd_anom"] = V.sd_vpd_anom_recent - V.sd_vpd_anom_hist
V["d_mean_vpd_abs"] = V.mean_vpd_abs_recent - V.mean_vpd_abs_hist
V = V.join(pts[["lc_class"]])

# per point deltas
P = R.pivot_table(index=["point_id", "lc_class", "h", "learner"], columns="period",
                  values=["theta", "se_hac", "std_effect", "se_std"]).reset_index()
P.columns = ["_".join([c for c in col if c]) for col in P.columns]
P["delta"] = P.theta_recent - P.theta_hist
P["se_delta"] = np.sqrt(P.se_hac_hist ** 2 + P.se_hac_recent ** 2)
P["delta_std"] = P.std_effect_recent - P.std_effect_hist
P["se_delta_std"] = np.sqrt(P.se_std_hist ** 2 + P.se_std_recent ** 2)
P.to_csv(T / "H6_point_deltas.csv", index=False)


def summarise(d, col, secol):
    x = d[col].dropna(); nz = x[x != 0]
    w = 1 / d[secol] ** 2
    pooled = float(np.sum(w * d[col]) / np.sum(w)); se_p = float(1 / np.sqrt(np.sum(w)))
    return {"n_points": len(x), "median": float(x.median()), "q25": float(x.quantile(.25)), "q75": float(x.quantile(.75)),
            "share_lt0": float((x < 0).mean()),
            "p_sign": float(stats.binomtest(int((nz < 0).sum()), len(nz), 0.5).pvalue) if len(nz) else np.nan,
            "p_wilcoxon": float(stats.wilcoxon(nz).pvalue) if len(nz) > 0 else np.nan,
            "pooled": pooled, "pooled_se": se_p, "p_pooled": float(2 * stats.norm.sf(abs(pooled / se_p)))}


out = []
for (hh, ln), d in P.groupby(["h", "learner"]):
    for grp, dd in [("all", d)] + list(d.groupby("lc_class")):
        for metric, col, secol in [("delta_theta", "delta", "se_delta"), ("delta_std_effect", "delta_std", "se_delta_std")]:
            s = summarise(dd, col, secol)
            vv = V.loc[dd.point_id.unique()]
            out.append({"h": hh, "learner": ln, "group": grp, "metric": metric,
                        "primary": (ln == "linear+lightgbm") and hh in (2, 4) and metric == "delta_theta", **s,
                        "median_theta_hist": float(dd.theta_hist.median()), "median_theta_recent": float(dd.theta_recent.median()),
                        "median_d_sd_vpd_anom": float(vv.d_sd_vpd_anom.median()), "median_d_mean_vpd_abs": float(vv.d_mean_vpd_abs.median())})
S = pd.DataFrame(out)
# BH-FDR over the 24 primary tests
prim = S[S.primary]
from statsmodels.stats.multitest import multipletests
pvals = np.concatenate([prim.p_sign.values, prim.p_wilcoxon.values, prim.p_pooled.values])
assert len(pvals) == 24, len(pvals)
qv = multipletests(pvals, method="fdr_bh")[1]
k = len(prim)
S.loc[prim.index, "q_sign"] = qv[:k]
S.loc[prim.index, "q_wilcoxon"] = qv[k:2 * k]
S.loc[prim.index, "q_pooled"] = qv[2 * k:]
S["note"] = "points are spatially dependent; tests and pooled SEs are optimistic"
S.to_csv(T / "H6_summary.csv", index=False)
V.to_csv(T / "H6_vpd_change.csv")

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
cols = ["h", "group", "n_points", "median_theta_hist", "median_theta_recent", "median", "q25", "q75", "share_lt0",
        "p_sign", "q_sign", "p_wilcoxon", "q_wilcoxon", "pooled", "pooled_se", "p_pooled", "q_pooled"]
print("\n=== PRIMARY: RZSM, B_primary, linear+lightgbm, delta theta (recent - hist), m3/m3 per 0.1 kPa")
print(S[S.primary][cols].round(5).to_string(index=False))
print("\n=== SUPPLEMENTARY: delta theta, all h, both learners (no FDR)")
print(S[(S.metric == "delta_theta") & ~S.primary][cols[:-6] + ["p_pooled"]].assign(learner=S.learner).round(5).to_string(index=False))
print("\n=== SUPPLEMENTARY: delta standardised effect, linear+lightgbm")
print(S[(S.metric == "delta_std_effect") & (S.learner == "linear+lightgbm")][["h", "group", "n_points", "median", "share_lt0", "p_sign", "p_wilcoxon", "pooled", "p_pooled"]].round(5).to_string(index=False))
print("\n=== VPD change per class (median over points, recent - hist)")
print(V.groupby("lc_class")[["sd_vpd_anom_hist", "sd_vpd_anom_recent", "d_sd_vpd_anom", "mean_vpd_abs_hist", "mean_vpd_abs_recent", "d_mean_vpd_abs"]].median().round(4).to_string())
print("all:", V[["d_sd_vpd_anom", "d_mean_vpd_abs"]].median().round(4).to_dict())
print("\nNote: points are spatially dependent; tests and pooled SEs are optimistic.")
