#!/usr/bin/env python3
"""Collect additional reliable, project-relevant datasets for GLOBAL AGRI-TRANSFORM.

Sources:
- Open-Meteo ERA5 historical archive (daily climate, ET0, soil moisture) for
  Turkish and Dutch agricultural locations, 2019-2025.
- KNMI daily weather station data (Netherlands), 2019-2025.
- World Bank indicators: irrigation, water withdrawal, rural population, youth
  unemployment, agricultural employment, internet use (TUR, NLD, 2000-2025).
- Eurostat: NEET youth, youth digital skills, youth unemployment, farm managers
  by age.
- Zenodo: City of Amersfoort (NL) SmartCityTrees soil moisture + climate sensors.

Run from the project root:  python3 datasets/collect_additional_data.py
"""

import io
import json
import os
import subprocess
import time
import urllib.parse
import zipfile

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
DATE_TAG = "2026-12-22"


def curl_bytes(url, timeout=90):
    res = subprocess.run(
        ["curl", "-s", "-L", "-m", str(timeout), url],
        capture_output=True,
    )
    if res.returncode != 0 or not res.stdout:
        raise RuntimeError(f"curl failed ({res.returncode}): {url}")
    return res.stdout


def curl_json(url, timeout=90):
    return json.loads(curl_bytes(url, timeout).decode("utf-8"))


def curl_json_retry(url, timeout=90, attempts=4):
    for i in range(attempts):
        d = curl_json(url, timeout)
        if isinstance(d, dict) and d.get("error"):
            reason = str(d.get("reason", ""))
            if "limit" in reason.lower() or "too many" in reason.lower():
                wait = 65 if i == 0 else 90
                print(f"  rate limited, waiting {wait}s...")
                time.sleep(wait)
                continue
            raise RuntimeError(f"API error: {d}")
        return d
    raise RuntimeError(f"API failed after retries: {url}")


# ---------------------------------------------------------------------------
# 1. Open-Meteo ERA5 daily climate + ET0 + soil moisture (TR + NL)
# ---------------------------------------------------------------------------
OPEN_METEO_LOCATIONS = [
    ("TUR", "Ankara", 39.9334, 32.8597),
    ("TUR", "Konya", 37.8746, 32.4932),
    ("TUR", "Sanliurfa", 37.1674, 38.7955),
    ("TUR", "Adana", 37.0000, 35.3213),
    ("TUR", "Izmir", 38.4237, 27.1428),
    ("TUR", "Antalya", 36.8969, 30.7133),
    ("TUR", "Bursa", 40.1885, 29.0610),
    ("TUR", "Kayseri", 38.7312, 35.4787),
    ("TUR", "Diyarbakir", 37.9144, 40.2306),
    ("TUR", "Samsun", 41.2867, 36.3300),
    ("NLD", "Wageningen", 51.9692, 5.6654),
    ("NLD", "Lelystad", 52.5185, 5.4714),
    ("NLD", "Emmeloord", 52.7108, 5.7486),
    ("NLD", "Leeuwarden", 53.2012, 5.7999),
    ("NLD", "Maastricht", 50.8514, 5.6910),
    ("NLD", "Naaldwijk", 51.9920, 4.2090),
]

OM_DAILY = ",".join([
    "temperature_2m_mean",
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "et0_fao_evapotranspiration",
    "soil_moisture_0_to_7cm_mean",
    "soil_moisture_7_to_28cm_mean",
    "soil_moisture_28_to_100cm_mean",
    "shortwave_radiation_sum",
    "wind_speed_10m_max",
    "relative_humidity_2m_mean",
])


def collect_open_meteo():
    out_dir = os.path.join(BASE, "open_meteo")
    os.makedirs(out_dir, exist_ok=True)
    meta = []
    for iso, name, lat, lon in OPEN_METEO_LOCATIONS:
        params = {
            "latitude": lat,
            "longitude": lon,
            "start_date": "2019-01-01",
            "end_date": "2025-12-31",
            "daily": OM_DAILY,
            "timezone": "auto",
            "models": "era5",
        }
        url = "https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode(params)
        data = curl_json_retry(url, timeout=120)
        daily = data["daily"]
        df = pd.DataFrame(daily)
        df = df.rename(columns={"time": "date"})
        df.insert(0, "country", iso)
        df.insert(1, "location", name)
        df.insert(2, "latitude", data.get("latitude", lat))
        df.insert(3, "longitude", data.get("longitude", lon))
        df.insert(4, "elevation_m", data.get("elevation"))
        path = os.path.join(out_dir, f"{iso.lower()}_{name.lower()}_daily_2019-2025.csv")
        df.to_csv(path, index=False)
        meta.append({
            "country": iso, "location": name, "requested_lat": lat,
            "requested_lon": lon, "grid_lat": data.get("latitude"),
            "grid_lon": data.get("longitude"), "elevation_m": data.get("elevation"),
            "rows": len(df), "file": os.path.basename(path),
        })
        print(f"open_meteo: {os.path.basename(path)} rows={len(df)}")
        time.sleep(8)
    with open(os.path.join(out_dir, "open_meteo_locations.json"), "w") as f:
        json.dump({
            "source": "Open-Meteo Historical Weather API (ERA5 reanalysis)",
            "url": "https://open-meteo.com/",
            "download_date": DATE_TAG,
            "variables": OM_DAILY.split(","),
            "locations": meta,
        }, f, indent=2)


# ---------------------------------------------------------------------------
# 2. KNMI daily station data (Netherlands)
# ---------------------------------------------------------------------------
KNMI_STATIONS = [
    (260, "de_bilt"),
    (269, "lelystad"),
    (270, "leeuwarden"),
    (280, "groningen"),
    (290, "twenthe"),
    (344, "rotterdam"),
    (380, "maastricht"),
    (235, "de_kooy"),
]

KNMI_COLUMNS = {
    "STN": "station", "YYYYMMDD": "date", "FG": "wind_mean_01ms",
    "FHX": "wind_max_hourly_01ms", "TG": "temp_mean_01c", "TN": "temp_min_01c",
    "TX": "temp_max_01c", "T10N": "temp_min_10cm_01c", "SQ": "sunshine_01h",
    "SP": "sunshine_01h_alt", "Q": "global_radiation_jcm2",
    "RH": "precipitation_01mm", "RHX": "precipitation_max_hourly_01mm",
    "UG": "humidity_mean_pct", "UX": "humidity_max_pct", "UN": "humidity_min_pct",
    "NG": "cloud_cover_octants", "EV24": "ref_et_makkink_01mm",
}


def collect_knmi():
    out_dir = os.path.join(BASE, "knmi")
    os.makedirs(out_dir, exist_ok=True)
    for stn, name in KNMI_STATIONS:
        url = (
            "https://cdn.knmi.nl/knmi/map/page/klimatologie/gegevens/"
            f"daggegevens/etmgeg_{stn}.zip"
        )
        raw = curl_bytes(url)
        zf = zipfile.ZipFile(io.BytesIO(raw))
        txt_name = [n for n in zf.namelist() if n.endswith(".txt")][0]
        lines = zf.read(txt_name).decode("latin-1").splitlines()
        header_idx = next(i for i, ln in enumerate(lines) if ln.startswith("# STN"))
        cols = [c.strip() for c in lines[header_idx].lstrip("# ").split(",")]
        rows = []
        for ln in lines[header_idx + 1:]:
            if not ln.strip():
                continue
            parts = [p.strip() for p in ln.split(",")]
            if len(parts) < len(cols):
                parts += [""] * (len(cols) - len(parts))
            rows.append(parts[:len(cols)])
        df = pd.DataFrame(rows, columns=cols)
        df = df.rename(columns=KNMI_COLUMNS)
        keep = [
            "station", "date", "precipitation_01mm", "temp_mean_01c",
            "temp_min_01c", "temp_max_01c", "humidity_mean_pct",
            "humidity_min_pct", "humidity_max_pct", "ref_et_makkink_01mm",
            "global_radiation_jcm2", "sunshine_01h", "wind_mean_01ms",
            "cloud_cover_octants",
        ]
        df = df[[c for c in keep if c in df.columns]].copy()
        df["date"] = pd.to_datetime(df["date"], format="%Y%m%d", errors="coerce")
        df = df[df["date"].dt.year.between(2019, 2025)]
        for c in df.columns:
            if c not in ("station", "date"):
                df[c] = pd.to_numeric(df[c], errors="coerce")
        # Convert KNMI units to standard units and keep source columns out.
        out = pd.DataFrame({
            "station": df["station"].astype(int),
            "date": df["date"].dt.strftime("%Y-%m-%d"),
            "precipitation_mm": df["precipitation_01mm"] / 10,
            "temp_mean_c": df["temp_mean_01c"] / 10,
            "temp_min_c": df["temp_min_01c"] / 10,
            "temp_max_c": df["temp_max_01c"] / 10,
            "humidity_mean_pct": df["humidity_mean_pct"],
            "humidity_min_pct": df["humidity_min_pct"],
            "humidity_max_pct": df["humidity_max_pct"],
            "ref_et_makkink_mm": df["ref_et_makkink_01mm"] / 10,
            "global_radiation_mj_m2": df["global_radiation_jcm2"] / 100,
            "sunshine_hours": df["sunshine_01h"] / 10,
            "wind_mean_ms": df["wind_mean_01ms"] / 10,
            "cloud_cover_octants": df["cloud_cover_octants"],
        })
        out["station_name"] = name
        path = os.path.join(out_dir, f"knmi_{stn}_{name}_daily_2019-2025.csv")
        out.to_csv(path, index=False)
        print(f"knmi: {os.path.basename(path)} rows={len(out)}")


# ---------------------------------------------------------------------------
# 3. World Bank: irrigation, water, rural youth indicators (TUR, NLD)
# ---------------------------------------------------------------------------
WB_INDICATORS = [
    "AG.LND.IRIG.AG.ZS",  # Agricultural irrigated land (% of total agricultural land)
    "ER.H2O.FWAG.ZS",     # Freshwater withdrawals, agriculture (% of total)
    "SP.RUR.TOTL.ZS",     # Rural population (% of total)
    "SL.UEM.1524.ZS",     # Youth unemployment (15-24, % of labour force)
    "SL.AGR.EMPL.ZS",     # Employment in agriculture (% of total employment)
    "IT.NET.USER.ZS",     # Individuals using the Internet (% of population)
]


def collect_worldbank():
    out_dir = os.path.join(BASE, "worldbank")
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for ind in WB_INDICATORS:
        url = (
            f"https://api.worldbank.org/v2/country/TUR;NLD/indicator/{ind}"
            "?format=json&date=2000:2025&per_page=1000"
        )
        d = curl_json(url)
        if len(d) < 2 or not d[1]:
            print(f"worldbank: no data for {ind}")
            continue
        for r in d[1]:
            rows.append({
                "indicator_code": ind,
                "indicator_name": r["indicator"]["value"],
                "country": r["country"]["value"],
                "country_iso3": r["countryiso3code"],
                "year": int(r["date"]),
                "value": r["value"],
            })
    df = pd.DataFrame(rows).dropna(subset=["value"])
    df = df.sort_values(["indicator_code", "country_iso3", "year"])
    path = os.path.join(out_dir, "wb_irrigation_youth_TUR_NLD_2000-2025.csv")
    df.to_csv(path, index=False)
    print(f"worldbank: {os.path.basename(path)} rows={len(df)}")
    print(df.groupby(["indicator_code", "country_iso3"]).size())


# ---------------------------------------------------------------------------
# 4. Eurostat: youth NEET, digital skills, unemployment, farm managers
# ---------------------------------------------------------------------------
def jsonstat_to_df(d):
    ids = d["id"]
    sizes = d["size"]
    cats = {}
    for k in ids:
        cats[k] = d["dimension"][k]["category"]
    values = d.get("value", {})
    if isinstance(values, list):
        values = {str(i): v for i, v in enumerate(values) if v is not None}
    rows = []
    for idx_str, val in values.items():
        idx = int(idx_str)
        coords = []
        rem = idx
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
    for k, vals in params.items():
        if isinstance(vals, (list, tuple)):
            q += [(k, v) for v in vals]
        else:
            q.append((k, vals))
    url = (
        "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
        + dataset + "?" + urllib.parse.urlencode(q)
    )
    d = curl_json(url, timeout=120)
    df = jsonstat_to_df(d)
    return d.get("label", dataset), df


def collect_eurostat():
    out_dir = os.path.join(BASE, "eurostat")
    os.makedirs(out_dir, exist_ok=True)

    # NEET rate (15-24 and 15-29, total/sex)
    label, df = eurostat_fetch("edat_lfse_20", {
        "geo": ["TR", "NL", "EU27_2020"],
        "wstatus": "NEMP",
        "unit": "PC",
        "sex": ["T", "M", "F"],
        "age": ["Y15-24", "Y15-29", "Y18-24"],
    })
    df = df[df["time"].astype(int) >= 2015]
    df["dataset_label"] = label
    df.to_csv(os.path.join(out_dir, "eurostat_neet_youth_2015-2025.csv"), index=False)
    print("eurostat NEET rows:", len(df))

    # Digital skills (16-24, 16-29)
    label, df = eurostat_fetch("isoc_sk_dskl_i21", {
        "geo": ["TR", "NL", "EU27_2020"],
        "ind_type": ["Y16_24", "Y16_29"],
        "unit": "PC_IND",
    })
    keep_indic = [
        "I_DSK2_BAB", "I_DSK2_AB", "I_DSK2_IC_S", "I_DSK2_DCC_BAB",
        "I_DSK2_SF_BAB", "I_DSK2_PS_BAB",
    ]
    df = df[df["indic_is"].isin(keep_indic)]
    df["dataset_label"] = label
    df.to_csv(os.path.join(out_dir, "eurostat_youth_digital_skills_2021-2026.csv"), index=False)
    print("eurostat digital skills rows:", len(df))

    # Youth unemployment (15-24, total/sex)
    label, df = eurostat_fetch("une_rt_a", {
        "geo": ["TR", "NL", "EU27_2020"],
        "age": "Y15-24",
        "sex": ["T", "M", "F"],
        "unit": "PC_ACT",
    })
    df = df[df["time"].astype(int) >= 2015]
    df["dataset_label"] = label
    df.to_csv(os.path.join(out_dir, "eurostat_youth_unemployment_2015-2025.csv"), index=False)
    print("eurostat youth unemployment rows:", len(df))

    # Farm managers by age (NL, EU27; Eurostat farm structure does not cover TR)
    label, df = eurostat_fetch("ef_m_farmang", {
        "geo": ["NL", "EU27_2020"],
        "statinfo": "TOTAL",
        "sex": "T",
        "so_eur": "TOTAL",
        "uaarea": "TOTAL",
        "unit": "HLD",
    })
    df = df[df["time"].astype(int) >= 2020]
    df["dataset_label"] = label
    df.to_csv(os.path.join(out_dir, "eurostat_farm_managers_age_NL_EU_2020-2023.csv"), index=False)
    print("eurostat farm managers rows:", len(df))


# ---------------------------------------------------------------------------
# 5. Zenodo: Amersfoort (NL) soil moisture + climate sensors
# ---------------------------------------------------------------------------
AMERSFOORT_FILES = [
    "smart_city_trees_soil_moisture_202304181150.csv",
    "smart_city_trees_climate_202304181204.csv",
]


def collect_amersfoort():
    out_dir = os.path.join(BASE, "zenodo_amersfoort_soiltrees")
    os.makedirs(out_dir, exist_ok=True)
    for fname in AMERSFOORT_FILES:
        url = f"https://zenodo.org/records/7860313/files/{fname}?download=1"
        raw = curl_bytes(url, timeout=180)
        path = os.path.join(out_dir, fname)
        with open(path, "wb") as f:
            f.write(raw)
        df = pd.read_csv(path, nrows=3)
        nrows = sum(1 for _ in open(path, errors="ignore")) - 1
        print(f"amersfoort: {fname} rows={nrows} cols={list(df.columns)[:10]}")


if __name__ == "__main__":
    collect_open_meteo()
    collect_knmi()
    collect_worldbank()
    collect_eurostat()
    collect_amersfoort()
    print("Done.")
