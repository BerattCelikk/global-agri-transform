#!/usr/bin/env python3
"""Round 5 data collection for GLOBAL AGRI-TRANSFORM (TUR + NLD).

Adds:
- Zenodo STEROPES_TURKIYE_DATASET: soil properties from 213 agricultural
  samples at Kocas (Konya Basin) and Dalaman, Turkiye (CC BY 4.0).
- Zenodo CliResDairy: drought-risk agricultural exposure data for Aydin
  Province, Turkiye (district crop layers, district boundaries, 3,674 dairy
  farm points; CC BY 4.0).
- Open-Meteo Climate API: CMIP6 HighResMIP daily temperature (mean, max) and
  precipitation for Ankara, Konya, Wageningen and Lelystad, 2015-2050,
  three models (MRI_AGCM3_2_S, EC_Earth3P_HR, MPI_ESM1_2_XR). CMIP6 data
  licence CC BY 4.0; free Open-Meteo API is for non-commercial use with
  attribution.

Run from the project root:  python3 datasets/collect_round5_data.py
"""

import csv
import io
import json
import os
import re
import sqlite3
import subprocess
import sys
import time
import urllib.parse
import zipfile

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
DOWNLOAD_DATE = "2026-12-22"


def curl_text(url, timeout=90, retries=4, delay=3):
    last = None
    for attempt in range(retries):
        p = subprocess.run(
            ["curl", "-s", "-L", "-m", str(timeout), "-A", UA,
             "-w", "\n__HTTP__:%{http_code}", url],
            capture_output=True, text=True,
        )
        body, _, status = p.stdout.rpartition("\n__HTTP__:")
        last = (status.strip(), body)
        if status.strip() == "200" and body:
            return body
        time.sleep(delay * (attempt + 1))
    raise RuntimeError(f"curl failed ({last[0] if last else '?'}): {url}")


def curl_json(url, **kwargs):
    return json.loads(curl_text(url, **kwargs))


def curl_file(url, dest, timeout=240, retries=4, delay=5, min_size=1024):
    code = "?"
    for attempt in range(retries):
        p = subprocess.run(
            ["curl", "-s", "-L", "-m", str(timeout), "-A", UA,
             "-o", dest, "-w", "%{http_code}", url],
            capture_output=True, text=True,
        )
        code = p.stdout.strip()
        if (code == "200" and os.path.exists(dest)
                and os.path.getsize(dest) >= min_size):
            return
        time.sleep(delay * (attempt + 1))
    raise RuntimeError(f"download failed ({code}): {url}")


def doi_metadata(doi):
    dc = curl_json(f"https://api.datacite.org/dois/{doi}")
    a = dc["data"]["attributes"]
    return {
        "source": "Zenodo",
        "doi": doi,
        "url": "https://zenodo.org/records/" + doi.rsplit(".", 1)[-1],
        "title": a["titles"][0]["title"],
        "license": a.get("rightsList"),
        "publication_date": a.get("published"),
        "creators": [c.get("name") for c in a.get("creators", [])],
        "descriptions": a.get("descriptions"),
        "download_date": DOWNLOAD_DATE,
    }


# ---------------------------------------------------------------------------
# 1. Zenodo STEROPES Turkiye soil dataset
# ---------------------------------------------------------------------------
STEROPES_DOI = "10.5281/zenodo.14137627"
STEROPES_URL = ("https://zenodo.org/records/14137627/files/"
                "STEROPES_TURKIYE_DATASET.xlsx?download=1")


def collect_steropes():
    out_dir = os.path.join(BASE, "zenodo_steropes_turkiye_soil")
    os.makedirs(out_dir, exist_ok=True)
    xlsx = os.path.join(out_dir, "STEROPES_TURKIYE_DATASET.xlsx")
    if not os.path.exists(xlsx) or os.path.getsize(xlsx) < 10000:
        curl_file(STEROPES_URL, xlsx, min_size=10000)
    # Validate xlsx (zip) signature.
    with open(xlsx, "rb") as fh:
        if fh.read(2) != b"PK":
            raise RuntimeError("STEROPES xlsx is not a valid xlsx file")

    kocas = pd.read_excel(xlsx, sheet_name="KOCAS")
    dalaman = pd.read_excel(xlsx, sheet_name="DALAMAN")
    kocas = kocas.rename(columns={
        "Soil_ID": "soil_id", "Sand%": "sand_pct", "Silt%": "silt_pct",
        "Clay%": "clay_pct", "EC": "ec", "pH": "ph", "CaCO3": "caco3",
        "OM": "om", "OC": "oc", "Bulk_Density": "bulk_density",
        "Agg_Stb": "agg_stb", "Moisture%": "moisture",
    })
    dalaman = dalaman.rename(columns={
        "Soil ID": "soil_id", "OM": "om", "OC": "oc",
        "moisture%": "moisture", "EC": "ec", "pH": "ph",
        "CaCO3%": "caco3", "Sand%": "sand_pct", "Silt%": "silt_pct",
        "Clay%": "clay_pct", "Bulk_Density": "bulk_density",
        "Agg_Stb": "agg_stb",
    })
    cols = ["site", "soil_id", "sand_pct", "silt_pct", "clay_pct", "ec",
            "ph", "caco3", "om", "oc", "bulk_density", "agg_stb", "moisture"]
    kocas.insert(0, "site", "Kocas")
    dalaman.insert(0, "site", "Dalaman")
    df = pd.concat([kocas[cols], dalaman[cols]], ignore_index=True)
    if len(df) != 213 or df.isna().any().any():
        raise RuntimeError(f"STEROPES row/missing check failed: {len(df)}")
    out_csv = os.path.join(out_dir, "steropes_turkiye_soil_samples.csv")
    df.to_csv(out_csv, index=False)

    meta = doi_metadata(STEROPES_DOI)
    meta["files"] = [
        {"key": "STEROPES_TURKIYE_DATASET.xlsx", "size": os.path.getsize(xlsx)},
        {"key": "steropes_turkiye_soil_samples.csv", "size": os.path.getsize(out_csv)},
    ]
    meta["sites"] = {
        "Kocas": "Konya Closed Basin, ~30 km south-east of Salt Lake (Tuz Golu); cold semi-arid climate; irrigated corn/wheat rotation",
        "Dalaman": "South-western Turkiye near the Aegean Sea; hot-summer Mediterranean climate; corn-wheat or wheat-sunflower rotation",
    }
    meta["rows"] = {"KOCAS": 131, "DALAMAN": 82, "total": 213}
    meta["columns"] = cols[1:]
    meta["notes"] = (
        "Original workbook has two sheets (KOCAS, DALAMAN) with slightly "
        "different column names; the CSV harmonises them. Column names keep "
        "the source labels (percent signs indicate percentages). The workbook "
        "does not give units for EC, pH, bulk density, aggregate stability or "
        "moisture; check the source publication before interpreting them."
    )
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"steropes: {len(df)} soil samples -> {out_csv}")
    return df


# ---------------------------------------------------------------------------
# 2. Zenodo CliResDairy Aydin drought exposure dataset
# ---------------------------------------------------------------------------
CLIRES_DOI = "10.5281/zenodo.18752450"
CLIRES_BASE = "https://zenodo.org/records/18752450/files/"
CLIRES_FILES = {
    "historical_crop_yields_district_level.zip": 22251418,
    "aydin_districts.gpkg": 1732608,
    "dairy_locations.geojson": 931122,
    "aydin_boundary.geojson": 150000,  # min size; valid file is ~189 KB
}


def collect_cliresdairy():
    out_dir = os.path.join(BASE, "zenodo_cliresdairy_aydin_drought")
    os.makedirs(out_dir, exist_ok=True)
    for name, expected in CLIRES_FILES.items():
        dest = os.path.join(out_dir, name)
        if not os.path.exists(dest) or os.path.getsize(dest) < expected // 2:
            print("cliresdairy: downloading", name)
            curl_file(CLIRES_BASE + name + "?download=1", dest,
                      min_size=expected // 2)
        if name.endswith(".zip"):
            if os.path.getsize(dest) != expected:
                curl_file(CLIRES_BASE + name + "?download=1", dest,
                          min_size=expected)
        elif name.endswith(".geojson"):
            try:
                with open(dest, encoding="utf-8") as fh:
                    json.load(fh)
            except Exception:
                curl_file(CLIRES_BASE + name + "?download=1", dest,
                          min_size=100000)
    # Validate zip and extracted GeoPackages.
    zpath = os.path.join(out_dir, "historical_crop_yields_district_level.zip")
    if os.path.getsize(zpath) != CLIRES_FILES[zpath.rsplit("/", 1)[-1]]:
        raise RuntimeError("CliResDairy zip size mismatch")
    with zipfile.ZipFile(zpath) as zf:
        if zf.testzip() is not None:
            raise RuntimeError("CliResDairy zip is corrupt")
        names = [n for n in zf.namelist() if n.lower().endswith(".gpkg")]
        if len(names) != 12:
            raise RuntimeError(f"expected 12 GeoPackages, found {len(names)}")
        zf.extractall(os.path.join(out_dir, "historical_crop_yields_district_level"))

    # Export a plain attribute CSV from the merged GeoPackage (no geometry).
    gpkg = os.path.join(out_dir, "historical_crop_yields_district_level",
                        "aydin_hist_crops.gpkg")
    con = sqlite3.connect(gpkg)
    cur = con.cursor()
    cur.execute('SELECT * FROM "merged" LIMIT 1')
    cols = [d[0] for d in cur.description if d[0] != "geom"]
    qcols = ",".join('"' + c.replace('"', '""') + '"' for c in cols)
    total_merged = cur.execute('SELECT COUNT(*) FROM "merged"').fetchone()[0]
    rows = cur.execute(
        f'SELECT {qcols} FROM "merged" WHERE "crop" IS NOT NULL'
    ).fetchall()
    empty_placeholders = total_merged - len(rows)
    con.close()
    crop_csv = os.path.join(out_dir, "aydin_hist_crops_attributes.csv")
    with open(crop_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        w.writerows(rows)

    # Export dairy farm points to CSV too.
    g = json.load(open(os.path.join(out_dir, "dairy_locations.geojson"),
                       encoding="utf-8"))
    feats = g.get("features", [])
    missing_coords = sum(
        1 for f in feats
        if f.get("properties", {}).get("Latitude") is None
        or f.get("properties", {}).get("Longitude") is None
    )
    dairy_csv = os.path.join(out_dir, "dairy_locations.csv")
    dcols = ["id", "district", "village", "latitude", "longitude", "sheet"]
    with open(dairy_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=dcols)
        w.writeheader()
        for f in feats:
            pr = f.get("properties", {})
            coords = (f.get("geometry") or {}).get("coordinates", [None, None])
            w.writerow({
                "id": pr.get("id", pr.get("field_1")),
                "district": pr.get("District", ""),
                "village": pr.get("Village", ""),
                "latitude": pr.get("Latitude", coords[1]),
                "longitude": pr.get("Longitude", coords[0]),
                "sheet": pr.get("Sheet", ""),
            })

    meta = doi_metadata(CLIRES_DOI)
    meta["files"] = [
        {"key": k, "size": os.path.getsize(os.path.join(out_dir, k))}
        for k in CLIRES_FILES
    ] + [
        {"key": "aydin_hist_crops_attributes.csv", "size": os.path.getsize(crop_csv)},
        {"key": "dairy_locations.csv", "size": os.path.getsize(dairy_csv)},
    ]
    meta["contents"] = {
        "historical_crop_yields_district_level.zip": "12 GeoPackages: merged district crop layer (198 rows, 17 districts) plus 11 crop layers (barley, clover, grasses, maize forage, oats, peas, rye grass, sorghum, triticale, vetches, wheat) with production area (decare), production (tonnes), yield (kg/decare) and share in province/Turkey production.",
        "aydin_districts.gpkg": "17 district boundaries (layer ilce_sinirlari).",
        "dairy_locations.geojson": "3,674 dairy farm member point locations in 17 districts (district, village, lat, lon).",
        "aydin_boundary.geojson": "Aydin province boundary (1 feature).",
    }
    meta["rows"] = {
        "merged_crop_rows_total": total_merged,
        "merged_crop_rows_with_data": len(rows),
        "merged_crop_empty_placeholders": empty_placeholders,
        "dairy_farm_points": len(feats),
        "dairy_points_without_coordinates": missing_coords,
        "districts": 17,
    }
    meta["notes"] = (
        "Crop GeoPackage layers have no year column; the zip name calls the "
        "data historical but the files provide one set of values per district "
        "and crop. Check the linked CLIMAAX/source publication for the "
        "reference year. The merged layer has 198 rows; 46 of them are empty "
        "placeholder rows and were left out of the CSV export (the GPKG keeps "
        "them). Column names are Turkish in the source and kept in the CSV. "
        "Dairy point file has 3,674 points; 24 points have no coordinates in "
        "the source GeoJSON and are kept with empty latitude/longitude."
    )
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"cliresdairy: {len(rows)} crop rows, {len(feats)} dairy points, "
          f"{empty_placeholders} empty placeholders, {missing_coords} points without coordinates")
    return rows, feats


# ---------------------------------------------------------------------------
# 3. Open-Meteo Climate API: CMIP6 HighResMIP projections, 2015-2050
# ---------------------------------------------------------------------------
CMIP6_MODELS = ["MRI_AGCM3_2_S", "EC_Earth3P_HR", "MPI_ESM1_2_XR"]
CMIP6_LOCATIONS = [
    {"country": "TUR", "location": "Ankara", "latitude": 39.9334, "longitude": 32.8597},
    {"country": "TUR", "location": "Konya", "latitude": 37.8746, "longitude": 32.4932},
    {"country": "NLD", "location": "Wageningen", "latitude": 51.9692, "longitude": 5.6654},
    {"country": "NLD", "location": "Lelystad", "latitude": 52.5185, "longitude": 5.4714},
]
CMIP6_PERIODS = [("2015-01-01", "2032-12-31"), ("2033-01-01", "2050-12-31")]
CMIP6_VARS = ["temperature_2m_mean", "temperature_2m_max", "precipitation_sum"]
OM_URL = "https://climate-api.open-meteo.com/v1/climate"


def om_climate_get(params):
    url = OM_URL + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        p = subprocess.run(
            ["curl", "-s", "-L", "-m", "150", "-A", UA,
             "-w", "\n__HTTP__:%{http_code}", url],
            capture_output=True, text=True,
        )
        body, _, status = p.stdout.rpartition("\n__HTTP__:")
        status = status.strip()
        try:
            d = json.loads(body)
        except Exception:
            d = None
        if status == "200" and d is not None and not (
                isinstance(d, dict) and d.get("error")):
            return d
        reason = d.get("reason") if isinstance(d, dict) else body[:200]
        print(f"open-meteo retry {attempt + 1} (HTTP {status}): {reason}")
        time.sleep(65)
    raise RuntimeError(f"Open-Meteo climate request failed: {reason}")


def collect_cmip6():
    out_dir = os.path.join(BASE, "open_meteo_cmip6")
    os.makedirs(out_dir, exist_ok=True)
    daily_path = os.path.join(
        out_dir, "open_meteo_cmip6_daily_TUR_NLD_2015-2050.csv"
    )
    annual_path = os.path.join(
        out_dir, "open_meteo_cmip6_annual_TUR_NLD_2015-2050.csv"
    )
    meta_path = os.path.join(out_dir, "metadata.json")

    value_cols = ["temperature_2m_mean_c", "temperature_2m_max_c", "precipitation_mm"]
    if os.path.exists(daily_path):
        print("cmip6: reading existing daily CSV")
        df = pd.read_csv(daily_path)
    else:
        lats = ",".join(str(x["latitude"]) for x in CMIP6_LOCATIONS)
        lons = ",".join(str(x["longitude"]) for x in CMIP6_LOCATIONS)
        rows = []
        request_count = 0
        for model in CMIP6_MODELS:
            for start, end in CMIP6_PERIODS:
                if request_count:
                    time.sleep(62)  # API window is 600 cost units per 60 seconds
                params = {
                    "latitude": lats, "longitude": lons,
                    "start_date": start, "end_date": end,
                    "models": model, "daily": ",".join(CMIP6_VARS),
                }
                print(f"cmip6: requesting {model} {start}..{end}")
                d = om_climate_get(params)
                request_count += 1
                if not isinstance(d, list) or len(d) != len(CMIP6_LOCATIONS):
                    raise RuntimeError(f"unexpected Open-Meteo response for {model}")
                for loc_req, loc_resp in zip(CMIP6_LOCATIONS, d):
                    daily = loc_resp["daily"]
                    for i, date in enumerate(daily["time"]):
                        rows.append({
                            "country": loc_req["country"],
                            "location": loc_req["location"],
                            "model": model,
                            "date": date,
                            "temperature_2m_mean_c": daily["temperature_2m_mean"][i],
                            "temperature_2m_max_c": daily["temperature_2m_max"][i],
                            "precipitation_mm": daily["precipitation_sum"][i],
                        })
        if not rows:
            raise RuntimeError("empty CMIP6 data")
        df = pd.DataFrame(rows)

    # Some source models end before 2050 (EC_Earth3P_HR has no 2050 values).
    # Remove rows where all three values are empty; keep partial values.
    all_null = df[value_cols].isna().all(axis=1)
    dropped_empty = int(all_null.sum())
    if dropped_empty:
        df = df.loc[~all_null].copy()
    if df.empty or df[value_cols].isna().any().any():
        raise RuntimeError("CMIP6 data contains missing values after cleanup")
    if df["date"].min() != "2015-01-01":
        raise RuntimeError(f"unexpected start date: {df['date'].min()}")
    df = df.sort_values(["country", "location", "model", "date"]).reset_index(drop=True)
    df.to_csv(daily_path, index=False)
    coverage = {
        m: {"start": str(v["min"]), "end": str(v["max"]), "rows": int(v["count"])}
        for m, v in df.groupby("model")["date"].agg(["min", "max", "count"]).to_dict("index").items()
    }

    d = df.copy()
    d["year"] = d["date"].str[:4].astype(int)
    d["hot_day"] = (d["temperature_2m_max_c"] >= 30).astype(int)
    d["dry_day"] = (d["precipitation_mm"] < 1.0).astype(int)
    g = d.groupby(["country", "location", "model", "year"], as_index=False).agg(
        tmean_c=("temperature_2m_mean_c", "mean"),
        tmax_mean_c=("temperature_2m_max_c", "mean"),
        hot_days_ge30=("hot_day", "sum"),
        precip_total_mm=("precipitation_mm", "sum"),
        dry_days_lt1mm=("dry_day", "sum"),
    )
    for c in ["tmean_c", "tmax_mean_c", "precip_total_mm"]:
        g[c] = g[c].round(2)
    g.to_csv(annual_path, index=False)

    meta = {
        "source": "Open-Meteo Climate API (CMIP6 HighResMIP models, downscaled with ERA5-Land)",
        "url": "https://open-meteo.com/en/docs/climate-api",
        "api_url": OM_URL,
        "download_date": DOWNLOAD_DATE,
        "license": "CMIP6 model data under CC BY 4.0; attribution to CMIP6 programme and Open-Meteo required. Free Open-Meteo API is for non-commercial use.",
        "models": {
            "MRI_AGCM3_2_S": "Meteorological Research Institute, Japan; 20 km native resolution",
            "EC_Earth3P_HR": "EC-Earth consortium / SMHI, Europe; 29 km native resolution",
            "MPI_ESM1_2_XR": "Max Planck Institute for Meteorology, Germany; 51 km native resolution",
        },
        "locations": CMIP6_LOCATIONS,
        "period": ["2015-01-01", "2050-12-31"],
        "variables_daily": {
            "temperature_2m_mean_c": "Daily mean air temperature at 2 m (deg C)",
            "temperature_2m_max_c": "Daily maximum air temperature at 2 m (deg C)",
            "precipitation_mm": "Daily precipitation sum (mm)",
        },
        "annual_summary_variables": {
            "tmean_c": "Mean of daily mean temperature over the year (deg C)",
            "tmax_mean_c": "Mean of daily maximum temperature over the year (deg C)",
            "hot_days_ge30": "Number of days with daily maximum temperature >= 30 deg C",
            "precip_total_mm": "Sum of daily precipitation over the year (mm)",
            "dry_days_lt1mm": "Number of days with precipitation < 1 mm",
        },
        "notes": "HighResMIP models are forced close to RCP8.5; projections are daily data downscaled to about 10 km with ERA5-Land. Compare the three models and treat absolute values with care; use trends and model spread. ET0 and soil moisture were not downloaded from this API. EC_Earth3P_HR has no values for 2050; its empty 2050 rows were removed (coverage ends 2049-12-31). The other two models cover 2015-2050.",
        "rows": {
            "daily": len(df), "annual": len(g),
            "removed_all_empty_rows": dropped_empty,
        },
        "coverage_by_model": coverage,
        "generated_with_script": "datasets/collect_round5_data.py",
    }
    with open(meta_path, "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"cmip6: {len(df)} daily rows, {len(g)} annual rows -> {out_dir}")
    return df


def main():
    collect_steropes()
    collect_cliresdairy()
    collect_cmip6()
    print("round 5 done")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
