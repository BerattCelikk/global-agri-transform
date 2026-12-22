r"""Manuscript figures from the existing result tables only (no new estimation, no smoothing, no simulation).
Inputs : results\tables\*.csv, results\diagnostics\synthetic_future_forcing_v2_summary.csv,
         data\points_batch1.csv, data\raw\boundaries\ne_50m_admin_0_countries.geojson (local, offline).
Outputs: results\figures\fig*.png (300 dpi) + .pdf, results\figures\FIGURES_LOG.md
Colours: categorical slots 1-3 of the reference palette (blue, orange, aqua; validated all-pairs for 3 series)
plus marker shape as secondary encoding; diverging blue<->red with neutral grey midpoint.
Usage: py scripts\make_figures.py <project_root>
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.lines import Line2D

root = Path(sys.argv[1]); T = root / "results" / "tables"; F = root / "results" / "figures"; F.mkdir(parents=True, exist_ok=True)
CM = 1 / 2.54; W2, W1 = 17.5 * CM, 8.5 * CM
C = {"cropland": "#2a78d6", "forest": "#eb6834", "grass_shrub": "#1baf7a"}
LBL = {"cropland": "Cropland", "forest": "Forest", "grass_shrub": "Grass/shrub"}
MRK = {"cropland": "o", "forest": "s", "grass_shrub": "^"}
LRN = {"linear+lightgbm": ("#2a78d6", "Linear + LightGBM (primary)"), "elastic_net": ("#eb6834", "Elastic net")}
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#ffffff"
DIV = LinearSegmentedColormap.from_list("bluered", ["#184f95", "#3987e5", "#cde2fb", "#f0efec", "#f6c9c8", "#e34948", "#a32f2e"])
EFF = "Effect on RZSM anomaly\n(m$^3$ m$^{-3}$ per 0.1 kPa VPD)"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Segoe UI", "DejaVu Sans"], "font.size": 8,
                     "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "axes.titleweight": "bold", "axes.titlecolor": INK,
                     "lines.linewidth": 1.5, "savefig.facecolor": SURF, "figure.facecolor": SURF, "axes.facecolor": SURF, "pdf.fonttype": 42})
LOG = []


def save(fig, name, sources, filters, n, stats, caption):
    for ext in ("png", "pdf"):
        fig.savefig(F / f"{name}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)
    LOG.append(f"## {name}\n- Caption (draft): {caption}\n- Source: {sources}\n- Filters: {filters}\n- Sites plotted: {n}\n- Statistics shown: {stats}\n")


def ref(ax, x0=False, y0=True):
    if y0: ax.axhline(0, color=AXIS, lw=0.8, zorder=1)
    if x0: ax.axvline(0, color=AXIS, lw=0.8, zorder=1)


def one2one(ax, xs, ys):
    lo, hi = np.nanmin([np.nanmin(xs), np.nanmin(ys)]), np.nanmax([np.nanmax(xs), np.nanmax(ys)])
    pad = 0.05 * (hi - lo); lo, hi = lo - pad, hi + pad
    ax.plot([lo, hi], [lo, hi], color=MUTED, lw=0.8, ls=":", zorder=1); ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
    from matplotlib.ticker import MaxNLocator
    ax.xaxis.set_major_locator(MaxNLocator(4)); ax.yaxis.set_major_locator(MaxNLocator(5))


def class_legend(ax, loc="upper left", extra=None):
    h = [Line2D([], [], ls="", marker=MRK[c], mfc=C[c], mec="white", ms=6, label=LBL[c]) for c in C]
    if extra: h += extra
    ax.legend(handles=h, loc=loc)


pts = pd.read_csv(root / "data" / "points_batch1.csv")
b1 = pd.read_csv(T / "batch1_dml_E1B.csv")
print("batch1 columns:", list(b1.columns))
prim = b1[(b1.spec == "B_primary") & (b1.learner == "linear+lightgbm")]

# ---------- fig1 site map ----------
d = prim[prim.h == 2].merge(pts[["point_id", "lat", "lon"]], on="point_id")
fig, ax = plt.subplots(figsize=(W2, 7.5 * CM))
gjp = root / "data" / "raw" / "boundaries" / "ne_50m_admin_0_countries.geojson"
outline = "none"
if gjp.exists():
    from shapely.geometry import shape
    gj = json.loads(gjp.read_text(encoding="utf-8"))
    for f in gj["features"]:
        if f["properties"].get("ADM0_A3") == "TUR":
            g = shape(f["geometry"])
            for p in getattr(g, "geoms", [g]):
                x, y = p.exterior.xy; ax.fill(x, y, color="#f5f5f3", ec=AXIS, lw=0.6, zorder=1)
            outline = "Natural Earth 1:50m admin-0 (local file)"
norm = TwoSlopeNorm(vcenter=0, vmin=min(d.theta.min(), -1e-5), vmax=max(d.theta.max(), 1e-5))
for c in C:
    e = d[d.lc_class == c]
    sig, ns = e[e.p_value < 0.05], e[e.p_value >= 0.05]
    ax.scatter(sig.lon, sig.lat, c=sig.theta, cmap=DIV, norm=norm, marker=MRK[c], s=40, ec=INK2, lw=0.5, zorder=3)
    ax.scatter(ns.lon, ns.lat, facecolors="white", ec=INK2, marker=MRK[c], s=40, lw=1.0, zorder=3)
sm = plt.cm.ScalarMappable(norm=norm, cmap=DIV); cb = fig.colorbar(sm, ax=ax, shrink=0.85, pad=0.01)
cb.set_label("Effect at h = 2 (m$^3$ m$^{-3}$ per 0.1 kPa VPD)", fontsize=7); cb.ax.tick_params(labelsize=6)
ax.set_xlim(25.5, 45.2); ax.set_ylim(35.6, 42.4); ax.set_aspect(1 / np.cos(np.radians(39))); ax.grid(False)
ax.set_xlabel("Longitude (°E)"); ax.set_ylabel("Latitude (°N)")
leg = [Line2D([], [], ls="", marker=MRK[c], mfc=MUTED, mec="white", ms=6, label=LBL[c]) for c in C]
leg.append(Line2D([], [], ls="", marker="o", mfc="white", mec=INK2, ms=6, label="Hollow (white): p ≥ 0.05"))
ax.legend(handles=leg, loc="lower left", ncol=4)
ax.set_title("E1-B effect of VPD on RZSM at h = 2 weeks (definition B, linear + LightGBM)")
save(fig, "fig1_site_map", "results/tables/batch1_dml_E1B.csv; data/points_batch1.csv", "spec=B_primary, learner=linear+lightgbm, h=2",
     len(d), f"colour = theta; hollow = p >= 0.05 ({int((d.p_value >= 0.05).sum())} sites); outline: {outline}",
     "Sixty pre-registered ERA5-Land sites coloured by the h = 2 effect; marker shape = land-cover class; hollow = not significant at 5%.")

# ---------- fig2 design comparison ----------
w = b1[b1.learner == "linear+lightgbm"].pivot_table(index=["point_id", "lc_class", "h"], columns="spec", values="theta").reset_index()
if {"original", "B_primary"} <= set(w.columns):
    fig, axs = plt.subplots(1, 2, figsize=(W2, 7.5 * CM))
    nflip = {}
    for a, h in zip(axs, [2, 4]):
        e0 = w[w.h == h]; flip = (np.sign(e0.original) != np.sign(e0.B_primary)); nflip[h] = int(flip.sum())
        for c in C:
            e = e0[e0.lc_class == c]; f = flip[e0.lc_class == c]
            a.scatter(e.original[~f], e.B_primary[~f], s=16, c=C[c], marker=MRK[c], ec="white", lw=0.5, zorder=3)
            a.scatter(e.original[f], e.B_primary[f], s=26, c=C[c], marker=MRK[c], ec=INK, lw=0.9, zorder=4)
        one2one(a, e0.original, e0.B_primary); ref(a, x0=True)
        a.set_title(f"h = {h} weeks: {nflip[h]} of {len(e0)} sites change sign")
        a.set_xlabel("Effect, original specification\n(m$^3$ m$^{-3}$ per 0.1 kPa VPD)"); a.set_ylabel(EFF if h == 2 else "")
    axs[0].set_ylabel("Effect, definition B\n(m$^3$ m$^{-3}$ per 0.1 kPa VPD)"); axs[1].set_ylabel("")
    class_legend(axs[0], extra=[Line2D([], [], ls="", marker="o", mfc=MUTED, mec=INK, mew=0.9, ms=6, label="Sign differs")])
    save(fig, "fig2_design_comparison", "results/tables/batch1_dml_E1B.csv", "learner=linear+lightgbm; spec original vs B_primary; h=2 and h=4",
         len(w[w.h == 2]), f"sign changes: h2 {nflip[2]}, h4 {nflip[4]}; dotted 1:1 line",
         "Per-site effect under the original specification versus definition B; dark-outlined markers change sign.")
else:
    LOG.append("## fig2_design_comparison\nSKIPPED: no original-spec estimates found.\n")

# ---------- fig3 horizon profile ----------
fig, axs = plt.subplots(1, 2, figsize=(W2, 6.5 * CM))
for i, (ln, (col, lab)) in enumerate(LRN.items()):
    e = b1[(b1.spec == "B_primary") & (b1.learner == ln)]
    if e.empty: continue
    g = e.groupby("h").theta; hs = np.array(sorted(g.groups)); x = np.arange(len(hs)) + (i - 0.5) * 0.18
    axs[0].vlines(x, g.quantile(.25).values, g.quantile(.75).values, color=col, lw=2)
    axs[0].plot(x, g.median().values, color=col, marker="o", ms=5, mec="white", label=lab)
    axs[1].plot(np.arange(len(hs)), 100 * e.groupby("h").theta.apply(lambda s: (s < 0).mean()).values, color=col, marker="o", ms=5, mec="white", label=lab)
for a in axs:
    a.set_xticks(range(len(hs))); a.set_xticklabels(hs); a.set_xlabel("Horizon h (weeks)")
ref(axs[0]); axs[0].set_ylabel(EFF); axs[0].set_title("Median and IQR across 60 sites"); axs[0].legend(loc="lower right")
axs[1].set_ylim(0, 105); axs[1].set_ylabel("Sites with negative effect (%)"); axs[1].set_title("Share of sites with a negative effect")
save(fig, "fig3_horizon_profile", "results/tables/batch1_dml_E1B.csv", "spec=B_primary; both learners; h=1,2,4,8,12", 60,
     "median, IQR and % negative per learner and horizon",
     "Effect of VPD on RZSM across horizons (definition B): median and interquartile range over 60 sites, and share of sites with a negative effect.")

# ---------- fig4 climate controls ----------
ci = pd.read_csv(T / "climate_lc_model_inputs.csv"); cm = pd.read_csv(T / "climate_lc_model.csv")
d = ci[ci.h == 2]
fig, axs = plt.subplots(1, 2, figsize=(W2, 6.5 * CM), sharey=True)
for a, col, lab, term in [(axs[0], "mean_VPD", "Site mean VPD, 1958–2024 (kPa)", "z_mean_VPD"), (axs[1], "elevation_m", "Elevation, ERA5-Land orography (m)", "z_elevation_m")]:
    for c in C:
        e = d[d.lc_class == c]; a.scatter(e[col], e.std_effect, s=16, c=C[c], marker=MRK[c], ec="white", lw=0.5, zorder=3)
    ref(a); r = cm[(cm.h == 2) & (cm.model == "lc_plus_climate") & (cm.estimator == "WLS") & (cm.term == term)].iloc[0]
    ptxt = "p < 0.001" if r.p_value < 0.001 else f"p = {r.p_value:.3f}"
    a.set_title(f"WLS coefficient {r.coef:+.4f} per SD ({ptxt})"); a.set_xlabel(lab)
axs[0].set_ylabel("Standardised effect at h = 2\n(SD RZSM per SD VPD)"); class_legend(axs[0], loc="lower right")
r2 = cm[(cm.h == 2) & (cm.model == "lc_plus_climate") & (cm.estimator == "WLS")].r2.iloc[0]
save(fig, "fig4_climate_controls", "results/tables/climate_lc_model_inputs.csv; results/tables/climate_lc_model.csv",
     "h=2; B_primary, linear+lightgbm; model lc_plus_climate, WLS, HC3", d.point_id.nunique(),
     f"WLS coefficients (z-scored predictors) shown in panel titles; model R² = {r2:.2f}",
     "Site standardised effect at h = 2 against mean VPD and elevation, coloured by land-cover class.")

# ---------- fig5 H6 ----------
h6 = pd.read_csv(T / "H6_point_deltas.csv"); hs6 = pd.read_csv(T / "H6_summary.csv")
fig, axs = plt.subplots(1, 3, figsize=(W2, 6.3 * CM), gridspec_kw={"width_ratios": [1, 1, 0.9], "wspace": 0.45})
for a, h in zip(axs[:2], [2, 4]):
    e0 = h6[(h6.h == h) & (h6.learner == "linear+lightgbm")]
    for c in C:
        e = e0[e0.lc_class == c]; a.scatter(e.theta_hist, e.theta_recent, s=14, c=C[c], marker=MRK[c], ec="white", lw=0.5, zorder=3)
    one2one(a, e0.theta_hist, e0.theta_recent); ref(a, x0=True)
    a.set_title(f"h = {h}: {int((e0.delta > 0).sum())} of {len(e0)} above 1:1"); a.set_xlabel("Effect, 1965–1994")
axs[0].set_ylabel("Effect, 1995–2024\n(m$^3$ m$^{-3}$ per 0.1 kPa VPD)"); class_legend(axs[1], loc="lower right")
from matplotlib.ticker import MaxNLocator
for a in axs[:2]: a.xaxis.set_major_locator(MaxNLocator(3))
for i, h in enumerate([2, 4]):
    e0 = h6[(h6.h == h) & (h6.learner == "linear+lightgbm")]
    y = np.full(len(e0), i) + (np.random.default_rng(0).random(len(e0)) - 0.5) * 0.3     # vertical jitter only, values unchanged
    axs[2].scatter(e0.delta, y, s=8, c=MUTED, ec="none", zorder=2)
    q = e0.delta.quantile([.25, .5, .75]).values
    axs[2].hlines(i, q[0], q[2], color=INK, lw=2.5, zorder=3); axs[2].plot(q[1], i, "o", color=INK, ms=5, zorder=4)
axs[2].axvline(0, color=AXIS, lw=0.8); axs[2].set_yticks([0, 1]); axs[2].set_yticklabels(["h = 2", "h = 4"])
axs[2].set_xlabel("Δ effect (recent − historical)"); axs[2].set_title("Distribution of Δ"); axs[2].grid(axis="y", visible=False)
q2 = hs6[(hs6.primary) & (hs6.group == "all") & (hs6.h == 2)].iloc[0]; q4 = hs6[(hs6.primary) & (hs6.group == "all") & (hs6.h == 4)].iloc[0]
save(fig, "fig5_H6_periods", "results/tables/H6_point_deltas.csv; results/tables/H6_summary.csv",
     "RZSM, B_primary, linear+lightgbm; h=2 and h=4; periods 1965–1994 vs 1995–2024", 60,
     f"counts above 1:1; median and IQR of delta (dots jittered vertically only). Not on figure but in summary: all-site BH q (sign/Wilcoxon/pooled) h2 {q2.q_sign:.4f}/{q2.q_wilcoxon:.4f}/{q2.q_pooled:.4f}, h4 {q4.q_sign:.4f}/{q4.q_wilcoxon:.4f}/{q4.q_pooled:.4f}",
     "Effect of VPD on RZSM in 1965–1994 versus 1995–2024, and the distribution of the per-site change (recent − historical).")

# ---------- fig6 CCI vs ERA5-Land SM1 ----------
cc = pd.read_csv(T / "cci_dml_E1B.csv")
cp = cc[(cc.spec == "B_primary") & (cc.learner == "linear+lightgbm")]
fig, axs = plt.subplots(1, 2, figsize=(W2, 7.5 * CM))
stats6 = []
for a, h in zip(axs, [2, 4]):
    pv = cp[cp.h == h].pivot_table(index=["point_id", "lc_class"], columns="outcome_source", values="theta").reset_index().dropna(subset=["CCI", "ERA5L_SM1"])
    for c in C:
        e = pv[pv.lc_class == c]; a.scatter(e.ERA5L_SM1, e.CCI, s=16, c=C[c], marker=MRK[c], ec="white", lw=0.5, zorder=3)
    one2one(a, pv.ERA5L_SM1, pv.CCI); ref(a, x0=True)
    rho = pv.ERA5L_SM1.corr(pv.CCI, method="spearman"); stats6.append(f"h{h}: rho={rho:.3f}, n={len(pv)}")
    a.text(0.97, 0.04, f"Spearman ρ = {rho:.2f}\nn = {len(pv)}", transform=a.transAxes, ha="right", va="bottom", fontsize=7, color=INK)
    a.set_title(f"h = {h} weeks"); a.set_xlabel("Effect, ERA5-Land SM1 (0–7 cm), same weeks")
axs[0].set_ylabel("Effect, ESA CCI SM (satellite)\n(m$^3$ m$^{-3}$ per 0.1 kPa VPD)"); class_legend(axs[1], loc="upper left")
save(fig, "fig6_cci_vs_era5", "results/tables/cci_dml_E1B.csv", "spec=B_primary, learner=linear+lightgbm; outcome CCI vs ERA5L_SM1 on CCI-valid weeks 1991–2024; h=2, h=4",
     "; ".join(stats6), "Spearman rho from the plotted points; 1:1 and zero lines",
     "Per-site effect with ESA CCI SM as outcome versus ERA5-Land SM1 on the same weeks.")

# ---------- figS1 synthetic ----------
sp = root / "results" / "diagnostics" / "synthetic_future_forcing_v2_summary.csv"
syn = pd.read_csv(sp)
fig, axs = plt.subplots(1, 2, figsize=(W2, 6.3 * CM))
for spec, col, lab in [("original", "#eb6834", "Original design"), ("B_weekly", "#2a78d6", "Definition B (week-by-week)")]:
    for ln, ls in [("linear+lightgbm", "-"), ("elastic_net", "--")]:
        e = syn[(syn.spec == spec) & (syn.learner == ln)].sort_values("h")
        axs[0].plot(e.h, e.bias, ls, color=col, marker="o", ms=4, mec="white", label=f"{lab}, {ln}")
        axs[1].plot(e.h, e.coverage, ls, color=col, marker="o", ms=4, mec="white")
ref(axs[0]); axs[0].set_ylabel("Bias (estimate − truth, model units)"); axs[0].set_title("Bias")
axs[1].axhline(0.95, color=MUTED, lw=0.8, ls=":"); axs[1].set_ylim(-0.05, 1.05); axs[1].set_ylabel("95% CI coverage"); axs[1].set_title("Coverage (12 replications)")
for a in axs: a.set_xticks([1, 4, 8, 12]); a.set_xlabel("Horizon h (weeks)")
fig.suptitle("Synthetic benchmark (simulated data)", fontsize=9, fontweight="bold", color=INK, y=1.02)
fig.legend(*axs[0].get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.24))
save(fig, "figS1_synthetic_benchmark", "results/diagnostics/synthetic_future_forcing_v2_summary.csv (copied from coordinator project; simulated data)",
     "spec in {original, B_weekly}; both learners; h=1,4,8,12", "n/a (12 simulated replications)", "bias and empirical 95% CI coverage",
     "Synthetic benchmark (simulated data): bias and 95% CI coverage of the original design and definition B. Solid = linear+LightGBM, dashed = elastic net.")

(F / "FIGURES_LOG.md").write_text("# FIGURES_LOG\n\nGenerated by scripts/make_figures.py from existing result tables only "
                                   "(no new estimation, smoothing or simulation; figS1 shows the coordinator's simulated benchmark). "
                                   "PNG 300 dpi + PDF, width 17.5 cm, 8 pt sans-serif. Colours: blue/orange/aqua (colour-blind-safe set of three) "
                                   "plus marker shape; diverging blue–red with grey zero for fig1.\n\n" + "\n".join(LOG), encoding="utf-8")
print("done", len(LOG))
