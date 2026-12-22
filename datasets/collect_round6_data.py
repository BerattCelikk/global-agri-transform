#!/usr/bin/env python3
"""Round 6 data collection for GLOBAL AGRI-TRANSFORM (TUR + NLD).

Adds:
- Open-Meteo Climate API: CMIP6 HighResMIP projections for the 12 project
  sites that had no projection file yet (Sanliurfa, Adana, Izmir, Antalya,
  Bursa, Kayseri, Diyarbakir, Samsun; Emmeloord, Leeuwarden, Maastricht,
  Naaldwijk), 2025-2050, 3 models, daily mean temperature and precipitation.
- Eurostat edat_lfse_29: youth NEET rates by degree of urbanisation
  (cities, towns and suburbs, rural areas), sex and age, NL and TR,
  2014-2025.
- CBS 80784ned: Dutch agricultural labour force by region (country,
  landsdelen, provinces, COROP), sex, 2000-2026.
- PDOK / RVO Basisregistratie Gewaspercelen (BRP) 2025 crop parcels for
  two project areas around Wageningen (Gelderland) and Lelystad (Flevoland),
  Public Domain Mark 1.0.
- Zenodo 10.5281/zenodo.14795916: projected daily air and soil temperature
  (5-100 cm depth) for 2030, 2050, 2070 and 2090 at Siverek and Birecik
  (Southeastern Anatolia Project region, Turkiye), RCP4.5 and RCP8.5,
  CC BY 4.0.

Run from the project root:  python3 datasets/collect_round6_data.py
Run one part only:           python3 datasets/collect_round6_data.py --only cmip6
Parts: cmip6, eurostat, cbs, brp, wsap (comma separated).
"""

import csv
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.parse

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
DOWNLOAD_DATE = "2026-12-22"


def curl_text(url, timeout=120, retries=4, delay=4):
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


def curl_file(url, dest, timeout=300, retries=4, delay=5, min_size=1024):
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


def _days_in_year(year):
    return 366 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 365


# ---------------------------------------------------------------------------
# 1. Open-Meteo Climate API: CMIP6 projections for the other 12 project sites
# ---------------------------------------------------------------------------
OM_URL = "https://climate-api.open-meteo.com/v1/climate"
CMIP6_MAIN_SITES = {"Ankara", "Konya", "Wageningen", "Lelystad"}
CMIP6_MODELS = {
    "MRI_AGCM3_2_S": "Meteorological Research Institute (MRI), Japan; 20 km native resolution",
    "EC_Earth3P_HR": "EC-Earth consortium / SMHI, Europe; 29 km native resolution",
    "MPI_ESM1_2_XR": "Max Planck Institute for Meteorology, Germany; 51 km native resolution",
}
CMIP6_VARS = ["temperature_2m_mean", "precipitation_sum"]
CMIP6_PERIOD = ("2025-01-01", "2050-12-31")


def om_climate_get(params):
    url = OM_URL + "?" + urllib.parse.urlencode(params)
    reason = None
    for attempt in range(6):
        p = subprocess.run(
            ["curl", "-s", "-L", "-m", "300", "-A", UA,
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
        print(f"open-meteo retry {attempt + 1} (HTTP {status}): {reason}",
              flush=True)
        if isinstance(reason, str) and "Daily API request limit" in reason:
            raise RuntimeError(f"Open-Meteo daily quota exhausted: {reason}")
        time.sleep(65)
    raise RuntimeError(f"Open-Meteo climate request failed: {reason}")


def collect_cmip6_other_sites():
    out_dir = os.path.join(BASE, "open_meteo_cmip6")
    os.makedirs(out_dir, exist_ok=True)
    daily_path = os.path.join(
        out_dir, "open_meteo_cmip6_other12_sites_daily_2025-2050.csv"
    )
    annual_path = os.path.join(
        out_dir, "open_meteo_cmip6_other12_sites_annual_2025-2050.csv"
    )
    meta_path = os.path.join(out_dir, "metadata_other12_sites.json")

    all_locs = json.load(open(
        os.path.join(BASE, "open_meteo", "open_meteo_locations.json"),
        encoding="utf-8",
    ))["locations"]
    locations = [
        {"country": x["country"], "location": x["location"],
         "requested_lat": x["requested_lat"],
         "requested_lon": x["requested_lon"]}
        for x in all_locs if x["location"] not in CMIP6_MAIN_SITES
    ]
    if len(locations) != 12:
        raise RuntimeError(f"expected 12 other sites, found {len(locations)}")

    value_cols = ["temperature_2m_mean_c", "precipitation_mm"]
    # Resumable: each model is saved to the daily CSV right after it arrives,
    # so a second run skips models that are already on disk (the free
    # Open-Meteo daily quota may stop the run after one or two models).
    if os.path.exists(daily_path):
        print("cmip6 other-sites: reading existing daily CSV")
        df = pd.read_csv(daily_path)
    else:
        df = pd.DataFrame(columns=[
            "country", "location", "model", "date",
            "temperature_2m_mean_c", "precipitation_mm",
        ])
    done_models = set(df["model"].unique().tolist()) if len(df) else set()
    lats = ",".join(str(x["requested_lat"]) for x in locations)
    lons = ",".join(str(x["requested_lon"]) for x in locations)
    request_count = 0
    for model in CMIP6_MODELS:
        if model in done_models:
            print(f"cmip6 other-sites: {model} already on disk, skipping")
            continue
        if request_count:
            # Each request is ~1,628 API calls; keep under 600 calls/min.
            time.sleep(180)
        params = {
            "latitude": lats, "longitude": lons,
            "start_date": CMIP6_PERIOD[0], "end_date": CMIP6_PERIOD[1],
            "models": model, "daily": ",".join(CMIP6_VARS),
        }
        print(f"cmip6 other-sites: requesting {model} "
              f"{CMIP6_PERIOD[0]}..{CMIP6_PERIOD[1]}", flush=True)
        d = om_climate_get(params)
        request_count += 1
        if not isinstance(d, list) or len(d) != len(locations):
            raise RuntimeError(
                f"unexpected Open-Meteo response for {model}: "
                f"{type(d)} {len(d) if isinstance(d, list) else ''}"
            )
        rows = []
        for loc_req, loc_resp in zip(locations, d):
            daily = loc_resp["daily"]
            for i, date in enumerate(daily["time"]):
                rows.append({
                    "country": loc_req["country"],
                    "location": loc_req["location"],
                    "model": model,
                    "date": date,
                    "temperature_2m_mean_c": daily["temperature_2m_mean"][i],
                    "precipitation_mm": daily["precipitation_sum"][i],
                })
        new_df = pd.DataFrame(rows)
        all_null = new_df[value_cols].isna().all(axis=1)
        new_df = new_df.loc[~all_null].copy()
        df = pd.concat([df, new_df], ignore_index=True)
        df = df.sort_values(["country", "location", "model", "date"]).reset_index(drop=True)
        df.to_csv(daily_path, index=False)
        print(f"cmip6 other-sites: saved {model} ({len(new_df)} rows), "
              f"models done: {sorted(df['model'].unique())}", flush=True)

    if df.empty:
        raise RuntimeError("empty CMIP6 other-sites data")
    all_null = df[value_cols].isna().all(axis=1)
    dropped_empty = int(all_null.sum())
    if dropped_empty:
        df = df.loc[~all_null].copy()
    df = df.sort_values(["country", "location", "model", "date"]).reset_index(drop=True)
    df.to_csv(daily_path, index=False)
    models_done = sorted(df["model"].unique().tolist())
    models_missing = sorted(set(CMIP6_MODELS) - set(models_done))

    coverage = {
        m: {"start": str(v["min"]), "end": str(v["max"]), "rows": int(v["count"])}
        for m, v in df.groupby("model")["date"].agg(["min", "max", "count"]).to_dict("index").items()
    }

    d = df.copy()
    d["year"] = d["date"].str[:4].astype(int)
    d["valid_day"] = d[value_cols].notna().all(axis=1)
    d["dry_day"] = (d["precipitation_mm"] < 1.0).astype(float)
    d.loc[~d["valid_day"], ["temperature_2m_mean_c", "precipitation_mm", "dry_day"]] = float("nan")
    g = d.groupby(["country", "location", "model", "year"], as_index=False).agg(
        valid_days=("valid_day", "sum"),
        tmean_c=("temperature_2m_mean_c", "mean"),
        precip_total_mm=("precipitation_mm", "sum"),
        dry_days_lt1mm=("dry_day", "sum"),
    )
    g["days_in_year"] = [_days_in_year(int(y)) for y in g["year"]]
    incomplete = int((g["valid_days"] < g["days_in_year"]).sum())
    mask = g["valid_days"] < g["days_in_year"]
    for c in ["tmean_c", "precip_total_mm", "dry_days_lt1mm"]:
        g.loc[mask, c] = float("nan")
    for c in ["tmean_c", "precip_total_mm"]:
        g[c] = g[c].round(2)
    g = g.drop(columns=["valid_day"], errors="ignore")
    g.to_csv(annual_path, index=False)

    meta = {
        "source": "Open-Meteo Climate API (CMIP6 HighResMIP models, downscaled with ERA5-Land)",
        "url": "https://open-meteo.com/en/docs/climate-api",
        "api_url": OM_URL,
        "download_date": DOWNLOAD_DATE,
        "license": "CMIP6 model data under CC BY 4.0; attribution to CMIP6 programme and Open-Meteo required. Free Open-Meteo API is for non-commercial use.",
        "subset": "The 12 project sites that are not in the main 4-site CMIP6 file (open_meteo_cmip6_daily_TUR_NLD_2015-2050.csv)",
        "models": CMIP6_MODELS,
        "models_in_file": models_done,
        "models_missing": models_missing,
        "locations": locations,
        "period": list(CMIP6_PERIOD),
        "variables_daily": {
            "temperature_2m_mean_c": "Daily mean air temperature at 2 m (deg C)",
            "precipitation_mm": "Daily precipitation sum (mm)",
        },
        "annual_summary_variables": {
            "valid_days": "Number of days in the year with both variables present",
            "days_in_year": "365 or 366",
            "tmean_c": "Mean of daily mean temperature over the year (deg C); empty if the year is incomplete",
            "precip_total_mm": "Sum of daily precipitation over the year (mm); empty if the year is incomplete",
            "dry_days_lt1mm": "Number of days with precipitation < 1 mm; empty if the year is incomplete",
        },
        "rows": {
            "daily": len(df), "annual": len(g),
            "removed_all_empty_rows": dropped_empty,
            "incomplete_years_left_empty": incomplete,
            "daily_nan_temperature": int(df["temperature_2m_mean_c"].isna().sum()),
            "daily_nan_precipitation": int(df["precipitation_mm"].isna().sum()),
        },
        "coverage_by_model": coverage,
        "notes": (
            "16 project sites have ERA5 observations; the 4 main sites (Ankara, "
            "Konya, Wageningen, Lelystad) already have 2015-2050 projections with "
            "mean/max temperature and precipitation in the main file. This file "
            "adds the other 12 sites for 2025-2050 with mean temperature and "
            "precipitation only, to stay inside the free Open-Meteo daily quota. "
            "HighResMIP models are forced close to RCP8.5. EC_Earth3P_HR has no "
            "2050 values (its empty 2050 rows were removed); check "
            "coverage_by_model. ET0 is not available from this API for these "
            "models (requesting it returns empty values)."
        ),
        "generated_with_script": "datasets/collect_round6_data.py",
    }
    with open(meta_path, "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"cmip6 other-sites: {len(df)} daily rows, {len(g)} annual rows; "
          f"dropped {dropped_empty} empty rows; coverage {coverage}; "
          f"models done {models_done}, missing {models_missing}", flush=True)
    return df


# ---------------------------------------------------------------------------
# 2. Eurostat edat_lfse_29: NEET rates by degree of urbanisation
# ---------------------------------------------------------------------------
def jsonstat_to_df(d):
    ids = d["id"]
    sizes = d["size"]
    cats = {k: d["dimension"][k]["category"] for k in ids}
    values = d.get("value", {})
    if isinstance(values, list):
        values = {str(i): v for i, v in enumerate(values) if v is not None}
    rows = []
    for idx_str, val in values.items():
        rem = int(idx_str)
        coords = []
        for size in reversed(sizes):
            coords.append(rem % size)
            rem //= size
        coords = list(reversed(coords))
        row = {"value": val}
        for k, pos in zip(ids, coords):
            cat = cats[k]
            code = None
            for c, p in cat["index"].items():
                if p == pos:
                    code = c
                    break
            if code is None:
                for c, p in cat["index"].items():
                    if isinstance(p, int) and p == pos:
                        code = c
                        break
            row[k] = code
            row[k + "_label"] = cat.get("label", {}).get(code, code)
        rows.append(row)
    return pd.DataFrame(rows)


def eurostat_fetch(dataset, params):
    q = [("format", "JSON"), ("lang", "EN")]
    for k, v in params.items():
        for item in (v if isinstance(v, (list, tuple)) else [v]):
            q.append((k, item))
    url = (
        "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
        + dataset + "?" + urllib.parse.urlencode(q)
    )
    d = curl_json(url, timeout=180)
    return d.get("label", dataset), jsonstat_to_df(d)


def collect_eurostat_neet_urban():
    outdir = os.path.join(BASE, "eurostat")
    os.makedirs(outdir, exist_ok=True)
    label, df = eurostat_fetch("edat_lfse_29", {
        "geo": ["NL", "TR"], "sinceTimePeriod": "2014",
    })
    df = df[df["time"].astype(int) >= 2014].copy()
    df["dataset_label"] = "edat_lfse_29: " + label
    df = df.sort_values(["geo", "deg_urb", "age", "sex", "time"]).reset_index(drop=True)
    path = os.path.join(
        outdir, "eurostat_neet_urbanisation_NL_TR_2014-2025.csv"
    )
    df.to_csv(path, index=False)
    by_geo_deg = {
        geo: sorted(sub["deg_urb"].dropna().unique().tolist())
        for geo, sub in df.groupby("geo")
    }
    by_geo_age = {
        geo: sorted(sub["age"].dropna().unique().tolist())
        for geo, sub in df.groupby("geo")
    }
    print(f"eurostat urban NEET: {len(df)} rows; deg_urb by geo {by_geo_deg}; "
          f"age by geo {by_geo_age}")
    return df


# ---------------------------------------------------------------------------
# 3. CBS 80784ned: Dutch agricultural labour force by region, sex, 2000-2026
# ---------------------------------------------------------------------------
CBS6_TABLE = "80784ned"
CBS6_BASE = f"https://opendata.cbs.nl/ODataApi/odata/{CBS6_TABLE}"
CBS6_TITLE = "Landbouw; arbeidskrachten naar regio"
CBS6_REGION_LEVEL = {
    "NL": "country", "LD": "landsdeel", "PV": "provincie", "CR": "corop",
}
CBS6_LEVEL_ORDER = {"country": 0, "landsdeel": 1, "provincie": 2, "corop": 3}
CBS6_SEX = {"1100": "total", "3000": "male", "4000": "female"}

# CBS DataProperties gives the same nine titles for three blocks of columns.
# The table summary lists three subjects in this order: number of workers,
# labour volume (arbeidsjaareenheden, annual work units) and number of
# holdings with the stated type of worker.
CBS6_SRC_NAMES = [
    "RegelmatigWerkzaamTotaal", "GezinsarbeidskrachtenTotaal",
    "Bedrijfshoofden", "Echtgenoten", "MeewerkendeFamilie",
    "NietGezinsarbeidskrachtenTotaal", "Bedrijfsleiders",
    "OverigeRegelmatigWerkzamePersonen", "NietRegelmatigWerkzaam",
]
CBS6_BLOCKS = [
    ("workers", [
        "regular_total", "family_total", "farm_heads", "spouses",
        "contributing_family", "non_family_total", "hired_managers",
        "other_regular", "irregular",
    ]),
    ("labour_volume_awu", [
        "regular_total", "family_total", "farm_heads", "spouses",
        "contributing_family", "non_family_total", "hired_managers",
        "other_regular", "irregular",
    ]),
    ("businesses", [
        "regular_total", "family_total", "with_farm_heads", "with_spouses",
        "with_contributing_family", "with_non_family_total",
        "with_hired_managers", "with_other_regular", "with_irregular",
    ]),
]
CBS6_MEASURE_COLS = []
for _i, (_prefix, _names) in enumerate(CBS6_BLOCKS):
    for _j, _name in enumerate(_names):
        _num = _i * 9 + _j + 1
        CBS6_MEASURE_COLS.append(
            (f"{_prefix}_{_name}", f"{CBS6_SRC_NAMES[_j]}_{_num}")
        )


def collect_cbs_agri_labour():
    out_dir = os.path.join(BASE, "cbs_nl")
    os.makedirs(out_dir, exist_ok=True)
    reg = curl_json(f"{CBS6_BASE}/RegioS?$format=json&$top=1000")
    regions = {v["Key"].strip(): v["Title"].strip() for v in reg["value"]}

    rows = []
    for prefix in ["NL", "LD", "PV", "CR"]:
        filter_expr = f"substringof('{prefix}',RegioS)"
        url = (f"{CBS6_BASE}/TypedDataSet?$format=json&$filter="
               + urllib.parse.quote(filter_expr) + "&$top=20000")
        d = curl_json(url, timeout=180)
        if "odata.nextLink" in d:
            raise RuntimeError("CBS agri labour response was truncated")
        for r in d.get("value", []):
            code = r["RegioS"].strip()
            if code[:2] != prefix:
                continue
            sex_key = r["Geslacht"].strip()[:4]
            year = int(r["Perioden"][:4])
            rec = {
                "region_code": code,
                "region_name": regions.get(code, ""),
                "region_level": CBS6_REGION_LEVEL[prefix],
                "year": year,
                "sex": CBS6_SEX.get(sex_key, sex_key),
            }
            for out_col, src_col in CBS6_MEASURE_COLS:
                rec[out_col] = r.get(src_col)
            rows.append(rec)

    rows.sort(key=lambda x: (
        CBS6_LEVEL_ORDER[x["region_level"]], x["region_code"],
        x["year"], ["total", "male", "female"].index(x["sex"])
        if x["sex"] in ("total", "male", "female") else 9,
    ))
    cols = (["region_code", "region_name", "region_level", "year", "sex"]
            + [c for c, _ in CBS6_MEASURE_COLS])
    path = os.path.join(out_dir, "cbs_agri_labour_region_2000-2026.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    years = sorted(set(r["year"] for r in rows))
    regions_n = len(set((r["region_code"], r["region_level"]) for r in rows))
    meta = {
        "source": "Statistics Netherlands (CBS), StatLine open data",
        "table_id": CBS6_TABLE,
        "table_title": CBS6_TITLE,
        "table_url": f"https://opendata.cbs.nl/statline/#/CBS/nl/dataset/{CBS6_TABLE}",
        "api_url": CBS6_BASE,
        "license": "CC BY 4.0 (attribution: Statistics Netherlands / CBS)",
        "download_date": DOWNLOAD_DATE,
        "geography": (
            "Netherlands: country (NL01), 4 landsdelen (LD), 12 provinces (PV), "
            "40 COROP regions (CR)"
        ),
        "years": [min(years), max(years)],
        "rows": len(rows),
        "regions": regions_n,
        "sex_values": ["total", "male", "female"],
        "columns": {
            "workers_*": "Number of persons working on agricultural holdings (persons); *_total, family_total, farm_heads, spouses, contributing_family, non_family_total, hired_managers, other_regular, irregular.",
            "labour_volume_awu_*": "Labour volume in annual work units (arbeidsjaareenheden) for the same categories.",
            "businesses_*": "Number of holdings with the stated type of worker (e.g. businesses_with_farm_heads, businesses_with_spouses).",
        },
        "notes": (
            "Source is the annual agricultural census (Landbouwtelling, part of "
            "the gecombineerde opgave). Labour data cover April-March before the "
            "census. Region is based on the main establishment address of the "
            "holding. 2026 figures are provisional, earlier years are final. "
            "CBS DataProperties repeats the same nine measure titles for three "
            "column blocks; the block order (workers, labour volume in annual "
            "work units, number of holdings) follows the table summary and was "
            "checked against national values. Sex categories: total, male, "
            "female."
        ),
        "generated_with_script": "datasets/collect_round6_data.py",
    }
    with open(os.path.join(out_dir, "metadata_agri_labour.json"), "w",
              encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"cbs agri labour: {len(rows)} rows, {regions_n} regions, "
          f"years {min(years)}-{max(years)} -> {path}")
    return rows


# ---------------------------------------------------------------------------
# 4. PDOK / RVO BRP crop parcels 2025 for Wageningen and Lelystad areas
# ---------------------------------------------------------------------------
BRP_WFS = "https://service.pdok.nl/rvo/brpgewaspercelen/wfs/v1_0"
BRP_OGC_ITEMS = ("https://api.pdok.nl/rvo/gewaspercelen/ogc/v1/"
                 "collections/brpgewas/items")
BRP_AREAS = {
    "wageningen": {
        "label": "Wageningen area (Gelderland)",
        "bbox": [5.62, 51.94, 5.72, 52.00],
    },
    "lelystad": {
        "label": "Lelystad area (Flevoland)",
        "bbox": [5.42, 52.47, 5.52, 52.53],
    },
}


def _ring_area_centroid(ring, lat0):
    """Approximate planar area (m2) and centroid (lon, lat) of one ring."""
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110540.0
    pts = [(p[0] * kx, p[1] * ky) for p in ring]
    n = len(pts)
    if n < 4:
        return 0.0, None
    a = 0.0
    cx = 0.0
    cy = 0.0
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        cross = x1 * y2 - x2 * y1
        a += cross
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    area = a / 2.0
    if abs(area) < 1e-9:
        return 0.0, None
    cx /= (6.0 * area)
    cy /= (6.0 * area)
    return abs(area), (cx / kx, cy / ky)


def _geometry_area_centroid(geom):
    """Approximate area (m2) and lon/lat centroid of a GeoJSON geometry."""
    if not geom:
        return 0.0, None
    gtype = geom.get("type")
    coords = geom.get("coordinates") or []
    if gtype == "Polygon":
        polys = [coords]
    elif gtype == "MultiPolygon":
        polys = coords
    else:
        return 0.0, None
    total = 0.0
    sx = 0.0
    sy = 0.0
    for rings in polys:
        if not rings:
            continue
        outer = rings[0]
        lat0 = sum(p[1] for p in outer) / len(outer)
        area, cen = _ring_area_centroid(outer, lat0)
        for hole in rings[1:]:
            harea, _ = _ring_area_centroid(hole, lat0)
            area -= harea
        if area <= 0 or cen is None:
            continue
        total += area
        sx += cen[0] * area
        sy += cen[1] * area
    if total <= 0:
        return 0.0, None
    return total, (sx / total, sy / total)


def _brp_fetch_area(key, bbox):
    """Fetch all BRP parcels in a lon/lat bbox via OGC API cursor paging."""
    params = {
        "bbox": ",".join(str(x) for x in bbox),
        "limit": "1000", "f": "json",
    }
    url = BRP_OGC_ITEMS + "?" + urllib.parse.urlencode(params)
    feats_by_id = {}
    pages = 0
    while url:
        d = curl_json(url, timeout=240)
        batch = d.get("features", [])
        if not batch and pages == 0:
            raise RuntimeError(f"BRP {key}: OGC API returned no features")
        for f in batch:
            fid = f.get("id")
            if not fid:
                raise RuntimeError("BRP feature without id")
            feats_by_id[fid] = f
        pages += 1
        nxt = [l["href"] for l in d.get("links", []) if l.get("rel") == "next"]
        url = nxt[0] if nxt else None
        if url:
            time.sleep(0.3)
    print(f"brp {key}: {pages} pages, {len(feats_by_id)} unique parcels")
    return [feats_by_id[k] for k in sorted(feats_by_id)]


def collect_pdok_brp():
    out_dir = os.path.join(BASE, "pdok_brp_nl")
    os.makedirs(out_dir, exist_ok=True)
    all_rows = []
    summary = {}
    for key, area in BRP_AREAS.items():
        print(f"brp: fetching {key} bbox {area['bbox']}")
        feats = _brp_fetch_area(key, area["bbox"])
        geojson = {
            "type": "FeatureCollection",
            "name": f"BRP gewaspercelen 2025 - {area['label']}",
            "crs": {"type": "name", "properties": {
                "name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
            "features": feats,
        }
        gj_path = os.path.join(out_dir, f"brp_{key}_2025.geojson")
        with open(gj_path, "w", encoding="utf-8") as fh:
            json.dump(geojson, fh, ensure_ascii=False)
        cats = {}
        years = set()
        for f in feats:
            pr = f.get("properties", {})
            area_m2, cen = _geometry_area_centroid(f.get("geometry"))
            if cen is not None:
                clon = round(cen[0], 6)
                clat = round(cen[1], 6)
            else:
                clon = clat = None
            all_rows.append({
                "site": key,
                "parcel_id": f.get("id", ""),
                "category": pr.get("category", ""),
                "crop": pr.get("gewas", ""),
                "crop_code": pr.get("gewascode"),
                "year": pr.get("jaar"),
                "status": pr.get("status", ""),
                "centroid_lon": clon,
                "centroid_lat": clat,
                "area_m2_approx": round(area_m2, 1),
            })
            cat = pr.get("category", "")
            cats[cat] = cats.get(cat, 0) + 1
            years.add(pr.get("jaar"))
        summary[key] = {
            "label": area["label"],
            "bbox_lonlat": area["bbox"],
            "parcels": len(feats),
            "categories": dict(sorted(cats.items(), key=lambda x: -x[1])),
            "years": sorted(str(y) for y in years if y is not None),
            "geojson_file": os.path.basename(gj_path),
        }
        print(f"brp {key}: {len(feats)} parcels -> {gj_path}")

    csv_path = os.path.join(out_dir, "brp_parcels_wageningen_lelystad_2025.csv")
    cols = ["site", "parcel_id", "category", "crop", "crop_code", "year",
            "status", "centroid_lon", "centroid_lat", "area_m2_approx"]
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(all_rows)

    meta = {
        "source": "Rijksdienst voor Ondernemend Nederland (RVO), Basisregistratie Gewaspercelen (BRP), via PDOK",
        "dataset": "BRP Gewaspercelen 2025 (definitief), reference date 15 May 2025",
        "url": "https://www.pdok.nl/introductie/-/article/basisregistratie-gewaspercelen-brp-",
        "ogc_api_url": "https://api.pdok.nl/rvo/gewaspercelen/ogc/v1",
        "ogc_items_url": BRP_OGC_ITEMS,
        "license": "Public Domain Mark 1.0 (open data, RVO/PDOK); attribution to RVO and PDOK recommended",
        "download_date": DOWNLOAD_DATE,
        "areas": summary,
        "rows": len(all_rows),
        "files": {
            "brp_wageningen_2025.geojson": "Parcel polygons in the Wageningen area (WGS84 lon/lat).",
            "brp_lelystad_2025.geojson": "Parcel polygons in the Lelystad area (WGS84 lon/lat).",
            "brp_parcels_wageningen_lelystad_2025.csv": "Parcel attributes with approximate centroid and area.",
        },
        "notes": (
            "Data are a bounding-box subset of the national BRP 2025 file, not "
            "the whole of the Netherlands. Parcels are declared agricultural "
            "parcels and include grassland, arable land, nature areas and "
            "landscape elements. Data were fetched from the PDOK OGC API "
            "Features with cursor paging (limit 1000 per page); the WFS "
            "service had a page limit and dropped some parcels after CRS "
            "reprojection, so it was not used. GeoJSON coordinates are WGS84 "
            "lon/lat (CRS84). Approximate parcel area and centroid were "
            "calculated from polygon rings with a local equirectangular "
            "projection (about 0.1% error); holes are subtracted from the "
            "area but not from the centroid. Crop names and categories are "
            "in Dutch."
        ),
        "generated_with_script": "datasets/collect_round6_data.py",
    }
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"brp: {len(all_rows)} parcels total -> {csv_path}")
    return all_rows


# ---------------------------------------------------------------------------
# 5. Zenodo 14795916: W-SAP air and soil temperature projections
# ---------------------------------------------------------------------------
WSAP_DOI = "10.5281/zenodo.14795916"
WSAP_RECORD = "14795916"
WSAP_FILES = {
    "Forecasted_Corrected_Air_Soil_Temperature.xlsx": 1900000,
    "Station_Information.xlsx": 5000,
}


def collect_wsap():
    out_dir = os.path.join(BASE, "zenodo_wsap_soil_temperature")
    os.makedirs(out_dir, exist_ok=True)
    for name, min_size in WSAP_FILES.items():
        dest = os.path.join(out_dir, name)
        if not os.path.exists(dest) or os.path.getsize(dest) < min_size:
            curl_file(
                f"https://zenodo.org/records/{WSAP_RECORD}/files/"
                f"{urllib.parse.quote(name)}?download=1",
                dest, min_size=min_size,
            )
        with open(dest, "rb") as fh:
            if fh.read(2) != b"PK":
                raise RuntimeError(f"W-SAP file is not a valid xlsx: {name}")

    xls = os.path.join(out_dir, "Forecasted_Corrected_Air_Soil_Temperature.xlsx")
    soil = pd.read_excel(xls, sheet_name="Soil Temperature")
    air = pd.read_excel(xls, sheet_name="Air Temperature")
    stations = pd.read_excel(os.path.join(out_dir, "Station_Information.xlsx"))
    stations.columns = [
        "station", "station_number", "latitude", "longitude", "elevation_m"
    ]

    if len(soil) != 29200 or len(air) != 5840:
        raise RuntimeError(f"W-SAP unexpected row counts: {len(soil)}, {len(air)}")
    if soil.isna().any().any() or air.isna().any().any():
        raise RuntimeError("W-SAP unexpected missing values")

    soil = soil.rename(columns={
        "Station": "station", "Date": "date", "Day": "day", "Month": "month",
        "Year": "year", "Forecasted": "temperature_c_forecasted",
        "Corrected": "temperature_c_corrected", "Depth (cm)": "depth_cm",
        "Climate Scenario (RCP4.5 or RCP8.5)": "scenario",
    })
    soil["date"] = soil["date"].astype(str).str[:10]
    soil_cols = ["station", "date", "year", "scenario", "depth_cm",
                 "temperature_c_forecasted", "temperature_c_corrected"]
    soil = soil[soil_cols]
    soil.to_csv(os.path.join(out_dir, "wsap_soil_temperature_daily_2030_2090.csv"),
                index=False)

    air = air.rename(columns={
        "Station": "station", "Date": "date", "Day": "day", "Month": "month",
        "Year": "year", "Forecasted": "temperature_c_forecasted",
        "Corrected": "temperature_c_corrected",
        "Climate Scenario (RCP4.5 or RCP8.5)": "scenario",
    })
    air["date"] = air["date"].astype(str).str[:10]
    air_cols = ["station", "date", "year", "scenario",
                "temperature_c_forecasted", "temperature_c_corrected"]
    air = air[air_cols]
    air.to_csv(os.path.join(out_dir, "wsap_air_temperature_daily_2030_2090.csv"),
               index=False)
    stations.to_csv(os.path.join(out_dir, "wsap_stations.csv"), index=False)

    meta = doi_metadata(WSAP_DOI)
    meta["source"] = "Zenodo (W-SAP region soil temperature projections)"
    meta["files"] = [
        {"key": name, "size": os.path.getsize(os.path.join(out_dir, name))}
        for name in list(WSAP_FILES) + [
            "wsap_soil_temperature_daily_2030_2090.csv",
            "wsap_air_temperature_daily_2030_2090.csv",
            "wsap_stations.csv",
        ]
    ]
    meta["rows"] = {"soil_temperature": len(soil), "air_temperature": len(air)}
    meta["stations"] = stations.to_dict("records")
    meta["years"] = sorted(int(y) for y in soil["year"].unique())
    meta["scenarios"] = sorted(soil["scenario"].unique().tolist())
    meta["soil_depths_cm"] = sorted(int(d) for d in soil["depth_cm"].unique())
    meta["notes"] = (
        "Daily series for four target years only (2030, 2050, 2070, 2090), not "
        "a continuous time series. Both forecasted (MarkSimGCM with 17 GCMs, "
        "STM2 soil model) and bias-corrected values (calibrated on 2003-2006 "
        "observations) are provided. Only air and soil temperature are in the "
        "workbook; precipitation and solar radiation are mentioned in the "
        "record description but are not included. Depths 5, 10, 20, 50 and "
        "100 cm. Stations: Siverek (17912) and Birecik (17966), Sanliurfa "
        "Province, Southeastern Anatolia Project region."
    )
    meta["generated_with_script"] = "datasets/collect_round6_data.py"
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"wsap: {len(soil)} soil rows, {len(air)} air rows, "
          f"{len(stations)} stations -> {out_dir}")
    return soil, air


def main():
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    parts = [
        ("eurostat", collect_eurostat_neet_urban),
        ("cbs", collect_cbs_agri_labour),
        ("brp", collect_pdok_brp),
        ("wsap", collect_wsap),
        ("cmip6", collect_cmip6_other_sites),
    ]
    for name, fn in parts:
        if only is None or name in only:
            fn()
    print("round 6 done")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
