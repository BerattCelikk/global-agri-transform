r"""figS2_sensitivity: RV_alpha per site (sorted), h=2 and h=4, linear+lightgbm, with horizontal lines at the
benchmarks' median partial R2 (with D and with Y). From results\tables\sens_ch_sites.csv only.
Usage: py scripts\make_figS2_sensitivity.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

root = Path(sys.argv[1]); F = root / "results" / "figures"
S = pd.read_csv(root / "results" / "tables" / "sens_ch_sites.csv")
S = S[S.learner == "linear+lightgbm"]
C = {"cropland": "#2a78d6", "forest": "#eb6834", "grass_shrub": "#1baf7a"}; LBL = {"cropland": "Cropland", "forest": "Forest", "grass_shrub": "Grass/shrub"}
MRK = {"cropland": "o", "forest": "s", "grass_shrub": "^"}
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"], "font.size": 8, "axes.titlesize": 8,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c3c2b7", "axes.grid": True,
                     "grid.color": "#e1e0d9", "grid.linewidth": 0.5, "legend.frameon": False, "xtick.color": "#52514e", "ytick.color": "#52514e",
                     "axes.labelcolor": "#52514e", "axes.titleweight": "bold"})
fig, axs = plt.subplots(1, 2, figsize=(17.5 / 2.54, 7.0 / 2.54), sharey=True)
lines = [("R2_D_P_t", "P$_t$ with VPD", "#6250d6", "--"), ("R2_Y_P_t", "P$_t$ with RZSM", "#6250d6", "-"),
         ("R2_D_RZSM_lag1", "RZSM$_{t-1}$ with VPD", "#898781", "--"), ("R2_Y_RZSM_lag1", "RZSM$_{t-1}$ with RZSM", "#898781", "-")]
for a, h in zip(axs, [2, 4]):
    d = S[S.h == h].sort_values("RV_alpha").reset_index(drop=True)
    for c in C:
        e = d[d.lc_class == c]
        a.scatter(e.index + 1, e.RV_alpha, s=12, c=C[c], marker=MRK[c], ec="white", lw=0.4, zorder=3, label=LBL[c])
    for col, lab, colr, ls in lines:
        v = d[col].median(); a.axhline(v, color=colr, lw=0.9, ls=ls, zorder=2)
    nz = int((d.RV_alpha > 0).sum())
    a.set_title(f"h = {h} weeks: RV$_{{\\alpha}}$ > 0 at {nz} of {len(d)} sites")
    a.set_xlabel("Sites, sorted by RV$_{\\alpha}$"); a.set_yscale("symlog", linthresh=1e-3); a.set_ylim(0, 0.3)
axs[0].set_ylabel("Robustness value RV$_{q=1,\\alpha=0.05}$\n(partial R$^2$)")
h1 = [Line2D([], [], ls="", marker=MRK[c], mfc=C[c], mec="white", ms=5, label=LBL[c]) for c in C]
h2 = [Line2D([], [], color=c, ls=ls, lw=0.9, label=f"median partial R$^2$: {lab}") for _, lab, c, ls in lines]
fig.legend(handles=h1 + h2, loc="lower center", ncol=4, fontsize=6.5, bbox_to_anchor=(0.5, -0.2))
fig.suptitle("Sensitivity to unobserved confounding (Cinelli & Hazlett 2020), definition B, linear + LightGBM — exploratory",
             fontsize=8, fontweight="bold", y=1.03)
for ext in ("png", "pdf"):
    fig.savefig(F / f"figS2_sensitivity.{ext}", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
im = Image.open(F / "figS2_sensitivity.png"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1] if im.mode == "RGBA" else None)
sm = bg.resize((900, round(bg.height * 900 / bg.width)), Image.LANCZOS); (F / "web").mkdir(exist_ok=True)
sm.save(F / "web" / "figS2_sensitivity_web.jpg", "JPEG", quality=80, optimize=True, progressive=True)
print("ok", (F / "web" / "figS2_sensitivity_web.jpg").stat().st_size)
