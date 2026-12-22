r"""Inputs for fig9 (QGIS change maps) from existing tables only:
data\gis\fig9_points.csv (Δθ h=2 linear+lightgbm with significance from its SE; change in mean VPD), and two colour bars.
Usage: py scripts\fig9_qgis_prep.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm, Normalize, to_hex

root = Path(sys.argv[1]); T = root / "results" / "tables"; G = root / "data" / "gis"; Q = root / "results" / "figures" / "qgis"
pts = pd.read_csv(root / "data" / "points_batch1.csv")[["point_id", "lat", "lon", "lc_class"]]
D = pd.read_csv(T / "H6_point_deltas.csv")
D = D[(D.h == 2) & (D.learner == "linear+lightgbm")][["point_id", "delta", "se_delta"]]
V = pd.read_csv(T / "H6_vpd_change.csv")[["point_id", "d_mean_vpd_abs"]]
X = pts.merge(D, on="point_id").merge(V, on="point_id")
X["z"] = X.delta / X.se_delta; X["sig"] = (X.z.abs() >= 1.96).astype(int)
DIV = LinearSegmentedColormap.from_list("bluered", ["#184f95", "#3987e5", "#cde2fb", "#f0efec", "#f6c9c8", "#e34948", "#a32f2e"])
SEQ = LinearSegmentedColormap.from_list("orange", ["#fde3d3", "#f6a77f", "#eb6834", "#b84313", "#7a2a08"])
m = max(abs(X.delta.min()), abs(X.delta.max()))
nD = TwoSlopeNorm(vcenter=0, vmin=-m, vmax=m)
nV = Normalize(vmin=0, vmax=float(np.ceil(X.d_mean_vpd_abs.max() * 20) / 20))
X["fill_d"] = [to_hex(DIV(nD(v))) if s else "#ffffff" for v, s in zip(X.delta, X.sig)]
X["fill_v"] = [to_hex(SEQ(nV(v))) for v in X.d_mean_vpd_abs]
X.to_csv(G / "fig9_points.csv", index=False)
plt.rcParams.update({"font.family": "Arial", "svg.fonttype": "none"})


def bar(cmap, norm, ticks, labels, name):
    fig = plt.figure(figsize=(14 / 25.4, 22 / 25.4), dpi=300); ax = fig.add_axes([0.04, 0.04, 0.22, 0.92])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=ax)
    cb.set_ticks(ticks); cb.set_ticklabels(labels); cb.ax.tick_params(labelsize=6, length=1.5, width=0.4, colors="#3a3a38", pad=1); cb.outline.set_linewidth(0.4)
    fig.savefig(Q / f"{name}.svg", transparent=True); plt.close(fig)


tk = [t for t in np.arange(-20, 21, 5) / 1e4 if -m <= t <= m]
bar(DIV, nD, tk, [f"{t * 1e4:+.0f}" if t else "0" for t in tk], "fig9_colorbar_delta")
tv = np.arange(0, nV.vmax + 1e-9, 0.05)
bar(SEQ, nV, tv, [f"{t:.2f}" for t in tv], "fig9_colorbar_vpd")
print("sites", len(X), "significant delta", int(X.sig.sum()), "delta range", X.delta.min(), X.delta.max(), "dVPD range", X.d_mean_vpd_abs.min(), X.d_mean_vpd_abs.max())
