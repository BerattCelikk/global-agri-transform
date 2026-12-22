r"""Build the Zenodo deposit folder deposit\VPD_RZSM_Turkiye_zenodo_v1 from existing files only (no recomputation).
Usage: py -X utf8 scripts\build_deposit.py <project_root>
"""
import sys, os, re, json, shutil, hashlib, zipfile
from pathlib import Path
import pandas as pd

root = Path(sys.argv[1]); OUT = root / "deposit" / "VPD_RZSM_Turkiye_zenodo_v1"
if OUT.exists():
    shutil.rmtree(OUT)
for d in ["sites", "series/weekly", "series/cci_daily", "results", "preregistration", "code", "figures"]:
    (OUT / d).mkdir(parents=True, exist_ok=True)
T = root / "results" / "tables"

# ---------------- 1. sites ----------------
pts = pd.read_csv(root / "data" / "points_batch1.csv")
ci = pd.read_csv(T / "climate_lc_model_inputs.csv").drop_duplicates("point_id")[["point_id", "mean_VPD", "mean_P", "mean_RZSM", "elevation_m"]]
cells = pd.read_csv(root / "data" / "processed" / "cci" / "cci_cells.csv")
qc = json.loads((root / "data" / "processed" / "pilot" / "pilot_qc_report.json").read_text())
st = json.loads((root / "logs" / "batch1_status.json").read_text())
rows = []
for r in pts.itertuples():
    s = st.get(r.point_id, {})
    rows.append({"site_id": r.point_id, "role": "analysis", "lat_requested": r.lat, "lon_requested": r.lon,
                 "era5land_grid_lat": s.get("grid_lat"), "era5land_grid_lon": s.get("grid_lon"), "land_cover_class": r.lc_class,
                 "land_cover_source": "ESA WorldCover 2021 v200 (class assigned in the pre-registered site list)", "stratum": r.stratum})
PCLS = {"KONYA": "cropland", "HARRAN": "cropland", "TRAKYA": "cropland", "YENICE": "forest", "TOROS": "forest", "ARDAHAN": "grass_shrub"}
PREQ = {"KONYA_CROP_p0": (37.60, 32.60), "HARRAN_CROP_IRR_p0": (36.95, 39.00), "TRAKYA_CROP_p0": (41.25, 27.00),
        "YENICE_FOREST_p0": (41.20, 32.35), "TOROS_FOREST_p0": (37.20, 31.15), "ARDAHAN_GRASS_p0": (41.05, 42.85)}
for k, v in qc.items():
    rows.append({"site_id": k, "role": "pilot", "lat_requested": PREQ[k][0], "lon_requested": PREQ[k][1],
                 "era5land_grid_lat": v["grid"][0][0], "era5land_grid_lon": v["grid"][0][1], "land_cover_class": PCLS[k.split("_")[0]],
                 "land_cover_source": "pilot site chosen by name (not from WorldCover sampling)", "stratum": "pilot"})
S = pd.DataFrame(rows).merge(ci.rename(columns={"point_id": "site_id", "mean_VPD": "mean_vpd_kPa_1958_2024", "mean_P": "mean_precip_mm_per_day_1958_2024",
                                               "mean_RZSM": "mean_rzsm_m3m3_1958_2024", "elevation_m": "elevation_m_era5land_orography"}), on="site_id", how="left")
S = S.merge(cells[["point_id", "cell_lat", "cell_lon", "dist_km", "cell_rule"]].rename(columns={"point_id": "site_id", "cell_lat": "cci_cell_lat",
            "cell_lon": "cci_cell_lon", "dist_km": "cci_cell_dist_km", "cell_rule": "cci_cell_rule"}), on="site_id", how="left")
S.to_csv(OUT / "sites" / "site_list.csv", index=False)

# ---------------- 2. series ----------------
for sid in S.site_id:
    sub = "batch1" if (root / "data" / "processed" / "batch1" / f"{sid}_weekly_anom.parquet").exists() else "pilot"
    w = pd.read_parquet(root / "data" / "processed" / sub / f"{sid}_weekly_anom.parquet")
    w.index.name = "week_end"; w.to_csv(OUT / "series" / "weekly" / f"{sid}.csv", float_format="%.7g")
    fc = root / "data" / "processed" / "cci" / f"{sid}_cci_daily.parquet"
    if fc.exists():
        pd.read_parquet(fc).to_csv(OUT / "series" / "cci_daily" / f"{sid}.csv", index=False, float_format="%.7g")

# ---------------- 3. results ----------------
for f in sorted(T.glob("*.csv")):
    shutil.copy2(f, OUT / "results" / f.name)
for f in sorted(T.glob("*.json")):
    shutil.copy2(f, OUT / "results" / f.name)
for f in [root / "results" / "NUMBERS.csv", root / "results" / "NUMBERS.md", root / "results" / "literature_comparison.csv",
          root / "results" / "literature_comparison.md", root / "results" / "INDEX.md", root / "results" / "README_cci.md",
          root / "results" / "diagnostics" / "synthetic_future_forcing_v2_summary.csv", root / "results" / "figures" / "FIGURES_LOG.md"]:
    shutil.copy2(f, OUT / "results" / f.name)
for f in sorted((root / "results").glob("*_log*.txt")):
    shutil.copy2(f, OUT / "results" / "logs_" + f.name if False else OUT / "results" / f.name)
for f in sorted((root / "results" / "figures").glob("*.p*")):
    if f.suffix in (".png", ".pdf"):
        shutil.copy2(f, OUT / "figures" / f.name)

# ---------------- 4. preregistration ----------------
for f in ["protocol_deviations.md", "protocol_deviation_2026-11-29.md", "prereg_2026-11-29_climate_lc_and_cci_sample.md",
          "prereg_2026-11-30_H6.md", "prereg_2026-11-30_sensitivity_magnitude.md", "posthoc_2026-11-30_sensitivity_and_magnitude.md"]:
    shutil.copy2(root / "logs" / f, OUT / "preregistration" / f)
shutil.copy2(root / "data" / "points_batch1.csv", OUT / "preregistration" / "points_batch1_preregistered.csv")
shutil.copy2(root / "env" / "checksums_prereg.csv", OUT / "preregistration" / "checksums_prereg.csv")

# ---------------- 5. code ----------------
code_files = [root / "pilot_run.py", root / "pilot_sens.py", root / "pilot_e1b.py", root / "run_all.ps1", root / "README_REPRO.md"] + sorted((root / "scripts").glob("*.py")) + sorted((root / "scripts").glob("*.ps1"))
home = str(Path(os.path.expandvars("%USERPROFILE%")))
for f in code_files:
    t = f.read_text(encoding="utf-8")
    t = t.replace(home + "\\Documents\\VPD_SM_Causal_Turkiye", "<project_root>").replace(home, "<user_home>")
    (OUT / "code" / f.name).write_text(t, encoding="utf-8")
print("code files", len(code_files))
