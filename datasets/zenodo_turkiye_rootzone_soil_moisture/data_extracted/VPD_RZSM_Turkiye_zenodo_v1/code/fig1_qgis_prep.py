r"""Prepare inputs for the QGIS version of figure 1 (no new estimation):
- data\gis\dem_tr.tif        ERA5-Land orography (m), 24-46E, 34-44N, EPSG:4326
- data\gis\hillshade_tr.tif  hillshade of that DEM (az 315, alt 45)
- data\gis\fig1_points.csv   60 batch-1 points with h=2 effect (B_primary, linear+lightgbm), p, class, fill colour
- results\figures\qgis\fig1_colorbar.png  colour bar matching the point colours
Usage: py scripts\fig1_qgis_prep.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, xarray as xr
import rasterio
from rasterio.transform import from_origin
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm, to_hex

root = Path(sys.argv[1]); G = root / "data" / "gis"; G.mkdir(parents=True, exist_ok=True)
Q = root / "results" / "figures" / "qgis"; Q.mkdir(parents=True, exist_ok=True)

z = xr.open_dataset(root / "data" / "raw" / "static" / "geo_1279l4_0.1x0.1.grib2_v4_unpack.nc")["z"].isel(time=0)
z = z.sel(latitude=slice(44, 34), longitude=slice(24, 46)) / 9.80665
dem = z.values.astype("float32")
lat0, lon0 = float(z.latitude[0]), float(z.longitude[0])
tr = from_origin(lon0 - 0.05, lat0 + 0.05, 0.1, 0.1)
prof = dict(driver="GTiff", height=dem.shape[0], width=dem.shape[1], count=1, crs="EPSG:4326", transform=tr, compress="deflate")
with rasterio.open(G / "dem_tr.tif", "w", dtype="float32", nodata=-9999, **prof) as d:
    d.write(dem, 1)
# hillshade on a 0.02 deg grid (bilinear interpolation of the 0.1 deg orography, display only)
from scipy.ndimage import zoom
F5 = 5
dem = zoom(dem, F5, order=1).astype("float32")
tr = from_origin(lon0 - 0.05, lat0 + 0.05, 0.1 / F5, 0.1 / F5)
prof = dict(driver="GTiff", height=dem.shape[0], width=dem.shape[1], count=1, crs="EPSG:4326", transform=tr, compress="deflate")
dy = 0.1 / F5 * 111320; dx = 0.1 / F5 * 111320 * np.cos(np.radians(39))
gy, gx = np.gradient(dem, dy, dx)
slope = np.pi / 2 - np.arctan(np.hypot(gx, gy) * 2.0)          # 2x vertical exaggeration
aspect = np.arctan2(-gx, gy)
az, alt = np.radians(315), np.radians(45)
hs = np.sin(alt) * np.sin(slope) + np.cos(alt) * np.cos(slope) * np.cos(az - np.pi / 2 - aspect)
hs = np.clip(255 * (hs + 1) / 2, 1, 255).astype("uint8")
import json
from rasterio.features import rasterize
from shapely.geometry import shape
gj = json.loads((root / "data" / "raw" / "boundaries" / "ne_10m_admin_0_countries.geojson").read_text(encoding="utf-8"))
land = rasterize([(shape(f["geometry"]), 1) for f in gj["features"]], out_shape=dem.shape, transform=tr, fill=0, all_touched=False)
hs[land == 0] = 0                     # sea -> nodata (Natural Earth 10m land), so the sea colour shows through
with rasterio.open(G / "hillshade_tr.tif", "w", dtype="uint8", nodata=0, **prof) as d:
    d.write(hs, 1)

b1 = pd.read_csv(root / "results" / "tables" / "batch1_dml_E1B.csv")
pts = pd.read_csv(root / "data" / "points_batch1.csv")
d = b1[(b1.spec == "B_primary") & (b1.learner == "linear+lightgbm") & (b1.h == 2)].merge(pts[["point_id", "lat", "lon"]], on="point_id")
DIV = LinearSegmentedColormap.from_list("bluered", ["#184f95", "#3987e5", "#cde2fb", "#f0efec", "#f6c9c8", "#e34948", "#a32f2e"])
vmin, vmax = d.theta.min(), max(d.theta.max(), -d.theta.min() * 0.25)
norm = TwoSlopeNorm(vcenter=0, vmin=vmin, vmax=vmax)
d["sig"] = (d.p_value < 0.05).astype(int)
d["fill"] = [to_hex(DIV(norm(t))) if s else "#ffffff" for t, s in zip(d.theta, d.sig)]
d["theta_e4"] = (d.theta * 1e4).round(2)
d[["point_id", "lat", "lon", "lc_class", "theta", "theta_e4", "p_value", "sig", "fill"]].to_csv(G / "fig1_points.csv", index=False)

plt.rcParams.update({"font.family": "Arial"})
CBW, CBH = 14 / 25.4, 20 / 25.4                     # exact layout size (14 x 20 mm) -> placed 1:1 in QGIS
fig = plt.figure(figsize=(CBW, CBH), dpi=300)
ax = fig.add_axes([0.04, 0.04, 0.22, 0.92])
sm = plt.cm.ScalarMappable(norm=norm, cmap=DIV)
cb = fig.colorbar(sm, cax=ax)
ticks = [t for t in [-0.0020, -0.0015, -0.0010, -0.0005, 0.0] if vmin <= t <= vmax]
cb.set_ticks(ticks); cb.set_ticklabels([f"{t * 1e4:.0f}" for t in ticks])
cb.ax.tick_params(labelsize=6, length=1.5, width=0.4, colors="#3a3a38", pad=1); cb.outline.set_linewidth(0.4)
plt.rcParams["svg.fonttype"] = "none"
fig.savefig(Q / "fig1_colorbar.png", dpi=300, transparent=True)
fig.savefig(Q / "fig1_colorbar.svg", transparent=True)
print("points", len(d), "nonsig", int((d.sig == 0).sum()), "theta range", d.theta.min(), d.theta.max())
