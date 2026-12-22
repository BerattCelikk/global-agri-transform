r"""Add Copernicus DEM / WorldCover cell statistics and the longitude band to sites/site_list.csv of the deposit,
and copy the static grid file into sites/. No recomputation of any estimate.
Usage: py -X utf8 scripts\add_site_static.py <deposit_folder> <turkiye_grid_0p1_static.csv>
"""
import sys, shutil
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1]); G = Path(sys.argv[2])
S = pd.read_csv(D / "sites" / "site_list.csv")
S = S.drop(columns=[c for c in S.columns if c.startswith(("elev_copdem90_", "wc_")) or c == "longitude_band"])
g = pd.read_csv(G)
g["k"] = list(zip(g.lat.round(1), g.lon.round(1)))
g = g.set_index("k")[["elev_mean_m", "elev_sd_m", "wc_crop", "wc_tree", "wc_grass", "wc_shrub"]]
g = g.rename(columns={"elev_mean_m": "elev_copdem90_mean_m", "elev_sd_m": "elev_copdem90_sd_m"})
keys = list(zip(S.lat_requested.round(1), S.lon_requested.round(1)))
add = g.reindex(keys).reset_index(drop=True)
S = pd.concat([S.reset_index(drop=True), add], axis=1)
# longitude band = stratum number + 1 (the stratum code actually used); pilot sites have no band
num = S.stratum.str.extract(r"_(\d+)$")[0]
S["longitude_band"] = (pd.to_numeric(num) + 1).astype("Int64")
S.to_csv(D / "sites" / "site_list.csv", index=False)
shutil.copy2(G, D / "sites" / G.name)
an = S.role == "analysis"
print("matched (all 66):", int(add.elev_copdem90_mean_m.notna().sum()), "of", len(S),
      "| analysis:", int(add.elev_copdem90_mean_m[an].notna().sum()), "of", int(an.sum()))
