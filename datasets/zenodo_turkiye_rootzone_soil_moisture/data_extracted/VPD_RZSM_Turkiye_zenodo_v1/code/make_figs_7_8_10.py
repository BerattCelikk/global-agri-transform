r"""fig7 (design schematic, no data), fig8 (annual median anomalies 1958-2024 with Sen/Mann-Kendall trend),
fig10 (illustrative driest-summer comparison). Existing series/tables only.
Usage: py scripts\make_figs_7_8_10.py <project_root>
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image

root = Path(sys.argv[1]); F = root / "results" / "figures"; T = root / "results" / "tables"; (F / "web").mkdir(exist_ok=True)
CM = 1 / 2.54; W2 = 17.5 * CM
C = {"cropland": "#2a78d6", "forest": "#eb6834", "grass_shrub": "#1baf7a"}; LBL = {"cropland": "Cropland", "forest": "Forest", "grass_shrub": "Grass/shrub"}
MRK = {"cropland": "o", "forest": "s", "grass_shrub": "^"}
INK, INK2, MUTED, AXIS = "#1f1f1d", "#52514e", "#898781", "#c3c2b7"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"], "font.size": 8, "axes.titlesize": 8,
                     "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": AXIS, "axes.grid": True, "grid.color": "#e1e0d9", "grid.linewidth": 0.5,
                     "legend.frameon": False, "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK2, "axes.titleweight": "bold",
                     "pdf.fonttype": 42})
LOG = {}


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(F / f"{name}.{ext}", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    im = Image.open(F / f"{name}.png"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1] if im.mode == "RGBA" else None)
    sm = bg.resize((900, round(bg.height * 900 / bg.width)), Image.LANCZOS)
    for q in (82, 75, 68):
        sm.save(F / "web" / f"{name}_web.jpg", "JPEG", quality=q, optimize=True, progressive=True)
        if (F / "web" / f"{name}_web.jpg").stat().st_size < 120 * 1024:
            break


# ---------------- fig7 design schematic ----------------
def node(ax, xy, text, fc="#ffffff", ec=INK, lw=0.9, w=0.2, h=0.17, bold=False, fs=6.6):
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.012,rounding_size=0.02", fc=fc, ec=ec, lw=lw, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=INK, zorder=4, fontweight="bold" if bold else "normal", linespacing=1.15)


def arrow(ax, a, b, color=MUTED, lw=1.0, ls="-", rad=0.0, shrinkA=22, shrinkB=22, z=2):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=8, color=color, lw=lw, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=shrinkA, shrinkB=shrinkB, zorder=z))


POS = {"W": (0.19, 0.56), "D": (0.50, 0.88), "F": (0.60, 0.28), "Y": (0.88, 0.66)}
SIZE = {"W": (0.37, 0.44), "D": (0.21, 0.15), "F": (0.31, 0.25), "Y": (0.22, 0.15)}
TXT = {"W": "W$_t$: confounders\nP, SSRD, WS at t\nlags 1–4 of P, SSRD,\nWS, VPD, SM1, RZSM\nseason, trend",
       "D": "VPD$_t$\n(treatment)", "F": "F$_{t+1..t+h}$\nweekly P, SSRD,\nWS, VPD after t", "Y": "RZSM$_{t+h}$\n(outcome)"}


def edge(a, b):
    """start/end points on the box borders of nodes a and b (straight line between centres)."""
    (xa, ya), (xb, yb) = POS[a], POS[b]
    def clip(x0, y0, x1, y1, w, h):
        dx, dy = x1 - x0, y1 - y0
        s = min((w / 2 + 0.012) / abs(dx) if dx else 1e9, (h / 2 + 0.012) / abs(dy) if dy else 1e9)
        return x0 + dx * s, y0 + dy * s
    return clip(xa, ya, xb, yb, *SIZE[a]), clip(xb, yb, xa, ya, *SIZE[b])


fig, axs = plt.subplots(1, 2, figsize=(W2, 8.2 * CM))
for k, (ax, title) in enumerate(zip(axs, ["(a) Original specification: F not held fixed", "(b) Definition B (E1-B): F held fixed week by week"])):
    ax.set_xlim(-0.03, 1.03); ax.set_ylim(-0.12, 1.0); ax.axis("off"); ax.set_title(title, loc="left", fontsize=7.5)
    hiF = "#eb6834"; hiD = "#2a78d6"
    node(ax, POS["W"], TXT["W"], fc="#f4f3ef", w=SIZE["W"][0], h=SIZE["W"][1])
    node(ax, POS["D"], TXT["D"], fc="#e3eefb", w=SIZE["D"][0], h=SIZE["D"][1])
    node(ax, POS["Y"], TXT["Y"], fc="#e3eefb", w=SIZE["Y"][0], h=SIZE["Y"][1])
    if k == 0:
        node(ax, POS["F"], TXT["F"], fc="#ffffff", w=SIZE["F"][0], h=SIZE["F"][1])
    else:
        node(ax, POS["F"], TXT["F"], fc="#f4f3ef", ec=INK, lw=1.8, w=SIZE["F"][0], h=SIZE["F"][1])
        ax.text(POS["F"][0] + SIZE["F"][0] / 2 + 0.02, POS["F"][1] - 0.09, "conditioned\non", ha="left", fontsize=6.3, color=INK2, style="italic")
    def A(a, b, **kw):
        p, q = edge(a, b); arrow(ax, p, q, shrinkA=0, shrinkB=0, **kw)
    A("W", "D"); A("W", "Y")
    A("W", "F", color=hiF if k == 0 else MUTED, lw=1.4 if k == 0 else 1.0)
    A("D", "F", color=hiF if k == 0 else MUTED, lw=1.4 if k == 0 else 1.0, ls="-" if k == 0 else (0, (2, 2)))
    A("F", "Y", color=hiF if k == 0 else MUTED, lw=1.4 if k == 0 else 1.0, ls="-" if k == 0 else (0, (2, 2)))
    A("D", "Y", color=hiD, lw=2.0)
    if k == 0:
        ax.text(0.5, -0.11, "Estimate mixes the direct path (blue) with the path\nthrough later weather and the common cause (orange).",
                ha="center", va="bottom", fontsize=6.5, color=INK2)
    else:
        ax.text(0.5, -0.11, "Estimate = direct effect of a one-week VPD pulse (blue);\npaths through F are blocked (dashed).",
                ha="center", va="bottom", fontsize=6.5, color=INK2)
save(fig, "fig7_design_schematic")
LOG["fig7_design_schematic"] = {"source": "none (schematic drawing; no data)", "filters": "—", "n": "—", "stats": "none",
                                "caption": "Causal diagram of the weekly design. (a) Original specification: later weather F (weekly P, SSRD, WS, VPD in weeks t+1..t+h) is not held fixed, so the estimate includes VPD_t → F → RZSM_{t+h} (persistence) and the common cause W → F → RZSM. (b) Definition B (E1-B): F is conditioned on week by week, so the estimate is the direct effect of a one-week VPD pulse."}

# ---------------- fig8 time series ----------------
pts = pd.read_csv(root / "data" / "points_batch1.csv")
ann = []
for pid in pts.point_id:
    w = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet").loc["1958-01-01":"2024-12-31"]
    a = w[["VPD", "RZSM"]].groupby(w.index.year).mean(); a["point_id"] = pid; ann.append(a)
A = pd.concat(ann); A.index.name = "year"; A = A.reset_index()
G = A.groupby("year").agg(vpd_med=("VPD", "median"), vpd_q25=("VPD", lambda s: s.quantile(.25)), vpd_q75=("VPD", lambda s: s.quantile(.75)),
                          rz_med=("RZSM", "median"), rz_q25=("RZSM", lambda s: s.quantile(.25)), rz_q75=("RZSM", lambda s: s.quantile(.75)))
G.to_csv(T / "fig8_annual_median_anomalies.csv")
trend = {}
for v in ["vpd_med", "rz_med"]:
    y = G[v].values; x = G.index.values.astype(float)
    sl, ic, lo, hi = stats.theilslopes(y, x, 0.95)
    tau, p = stats.kendalltau(x, y)
    trend[v] = {"sen_slope_per_decade": sl * 10, "ci95_per_decade": (lo * 10, hi * 10), "mk_tau": tau, "mk_p": p, "intercept": ic}
fig, axs = plt.subplots(2, 1, figsize=(W2, 9.5 * CM), sharex=True)
for ax, (v, q1, q3, lab, unit, col, lloc) in zip(axs, [("vpd_med", "vpd_q25", "vpd_q75", "VPD anomaly", "kPa", "#eb6834", "lower right"),
                                                      ("rz_med", "rz_q25", "rz_q75", "RZSM anomaly", "m$^3$ m$^{-3}$", "#2a78d6", "upper right")]):
    for (a0, a1, t), shade in zip([(1965, 1994, "1965–1994"), (1995, 2024, "1995–2024")], ["#f3f2ee", "#e9eef3"]):
        ax.axvspan(a0 - 0.5, a1 + 0.5, color=shade, zorder=0, lw=0)
    ax.fill_between(G.index, G[q1], G[q3], color=col, alpha=0.18, lw=0, label="IQR across 60 sites")
    ax.plot(G.index, G[v], color=col, lw=1.3, label="median across 60 sites")
    tr = trend[v]; xx = np.array([1958, 2024])
    ax.plot(xx, tr["intercept"] + tr["sen_slope_per_decade"] / 10 * xx, color=INK, lw=0.9, ls="--",
            label=f"Sen's slope {tr['sen_slope_per_decade']:+.3g} {unit} per decade (Mann–Kendall p {'< 0.001' if tr['mk_p'] < 0.001 else '= %.3f' % tr['mk_p']})")
    ax.axhline(0, color=AXIS, lw=0.8)
    ax.set_ylabel(f"{lab}\n({unit})")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.04 if ax is axs[1] else -0.02), ncol=3, fontsize=6.2) if False else None
ymax = axs[0].get_ylim()[1]
for (a0, a1, t) in [(1965, 1994, "1965–1994"), (1995, 2024, "1995–2024")]:
    axs[0].text((a0 + a1) / 2, ymax * 0.97, t, ha="center", va="top", fontsize=6.5, color=INK2)
axs[1].set_xlabel("Year"); axs[1].set_xlim(1957.5, 2024.5)
h0, l0 = axs[0].get_legend_handles_labels(); h1, l1 = axs[1].get_legend_handles_labels()
fig.legend(h0 + h1, [f"VPD: {x}" for x in l0] + [f"RZSM: {x}" for x in l1], loc="upper center", bbox_to_anchor=(0.5, 0.0),
           ncol=2, fontsize=6.3, columnspacing=1.5)
save(fig, "fig8_timeseries")
LOG["fig8_timeseries"] = {"source": "data/processed/batch1/<site>_weekly_anom.parquet (60 sites; anomalies vs fixed 1981–2010 DOY climatology); derived table results/tables/fig8_annual_median_anomalies.csv",
                          "filters": "1958–2024; calendar-year mean of weekly anomalies per site; median and IQR across sites", "n": 60,
                          "stats": "; ".join(f"{k}: Sen's slope {v['sen_slope_per_decade']:+.4g} per decade (95% CI {v['ci95_per_decade'][0]:+.4g} to {v['ci95_per_decade'][1]:+.4g}), Mann–Kendall tau {v['mk_tau']:+.3f}, p {v['mk_p']:.2g} (no autocorrelation correction)" for k, v in trend.items()),
                          "caption": "Annual mean weekly VPD and root-zone soil moisture anomalies, 1958–2024: median (line) and interquartile range (band) across the 60 sites; shaded periods are the two H6 windows; dashed lines Sen's slope."}

# ---------------- fig10 dry summer ----------------
M = pd.read_csv(T / "practical_magnitude_sites.csv")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(W2, 7.0 * CM), gridspec_kw={"width_ratios": [1.5, 1]})
for c in C:
    e = M[M.lc_class == c]; a1.scatter(e.B3_C_mm, e.B3_obs_mm, s=16, c=C[c], marker=MRK[c], ec="white", lw=0.5, label=LBL[c], zorder=3)
lo = min(M.B3_C_mm.min(), M.B3_obs_mm.min()) * 1.08; hi = max(0, M.B3_C_mm.max(), M.B3_obs_mm.max()) + 3
a1.plot([lo, hi], [lo, hi], color=MUTED, lw=0.8, ls=":"); a1.set_xlim(lo, hi); a1.set_ylim(lo, hi)
a1.axhline(0, color=AXIS, lw=0.8); a1.axvline(0, color=AXIS, lw=0.8)
a1.set_xlabel("VPD-attributable end-of-August change (mm, 0–100 cm)"); a1.set_ylabel("Observed end-of-August RZSM anomaly (mm)")
med = M.B3_ratio_C_obs.median()
a1.text(0.03, 0.97, f"n = {len(M)} sites\nmedian ratio (attributable / observed) = {med:.2f}", transform=a1.transAxes, va="top", fontsize=6.8, color=INK)
a1.text(0.97, 0.03, "illustrative: linear superposition of\nweekly responses (ERA5-Land)", transform=a1.transAxes, ha="right", va="bottom",
        fontsize=6.5, color=INK2, style="italic")
a1.legend(loc="lower left", bbox_to_anchor=(0.0, 0.62), fontsize=6.8); a1.set_title("(a) Driest summer at each site", loc="left")
yc = M.B3_dry_year.value_counts().sort_index()
a2.bar(yc.index, yc.values, color="#898781", width=0.8, zorder=3)
for yr, n in yc.items():
    if n >= 4:
        a2.text(yr, n + 0.3, str(yr), ha="center", fontsize=6.3, color=INK)
a2.set_xlabel("Year of driest summer (highest JJA mean VPD anomaly)"); a2.set_ylabel("Sites"); a2.set_title("(b) Which year", loc="left")
a2.set_ylim(0, yc.max() + 2.5)
from matplotlib.ticker import MaxNLocator
a2.yaxis.set_major_locator(MaxNLocator(integer=True))
save(fig, "fig10_dry_summer")
LOG["fig10_dry_summer"] = {"source": "results/tables/practical_magnitude_sites.csv (post hoc, exploratory; spec logs/prereg_2026-11-30_sensitivity_magnitude.md, part B3)",
                           "filters": "B_primary, linear+lightgbm pulse responses (h=1..12 interpolated); each site's driest summer", "n": len(M),
                           "stats": f"median ratio attributable/observed = {med:.3f}; driest-year counts: " + ", ".join(f"{y}: {n}" for y, n in M.B3_dry_year.value_counts().head(6).items()),
                           "caption": "Illustrative magnitude: VPD-attributable end-of-August root-zone soil moisture change in each site's driest summer (linear superposition of weekly pulse responses) versus the observed ERA5-Land anomaly; dotted 1:1 line. (b) Year of the driest summer across sites."}
json.dump({k: {kk: (list(vv) if isinstance(vv, tuple) else vv) for kk, vv in v.items()} for k, v in LOG.items()}, open(F / "figs_7_8_10_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(trend, indent=1, default=float))
