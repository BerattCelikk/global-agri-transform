#!/usr/bin/env python3
"""Round 4 data collection for GLOBAL AGRI-TRANSFORM (TUR + NLD).

Adds:
- World Bank: additional youth, rural, agriculture, education and renewable
  energy indicators for Turkiye and Netherlands, 2005-2024.
- Zenodo: Landsat-based irrigated dry-season cropping maps for Southeastern
  Anatolia (GAP), Turkiye, 1990-2018 (CC BY 4.0). 5 GeoTIFFs (30 m, EPSG:3035).
- CBS (Statistics Netherlands): youth (15-27) labour-market situation by
  Dutch region (country, landsdelen, provinces, COROP), 2005-2025 (CC BY 4.0).

Run from the project root:  python3 datasets/collect_round4_data.py
"""

import csv
import io
import json
import os
import subprocess
import sys
import time
import urllib.parse
import zipfile

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"


def curl_text(url, timeout=60, retries=4, delay=3):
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


def curl_file(url, dest, timeout=300, retries=3, delay=5):
    for attempt in range(retries):
        p = subprocess.run(
            ["curl", "-s", "-L", "-m", str(timeout), "-A", UA,
             "-o", dest, "-w", "%{http_code}", url],
            capture_output=True, text=True,
        )
        code = p.stdout.strip()
        if code == "200" and os.path.exists(dest) and os.path.getsize(dest) > 0:
            return
        time.sleep(delay * (attempt + 1))
    raise RuntimeError(f"download failed ({code}): {url}")


# ---------------------------------------------------------------------------
# 1. World Bank: additional youth / rural / agriculture / education indicators
# ---------------------------------------------------------------------------
WB_NEW_INDICATORS = {
    "SL.TLF.ACTI.1524.ZS": "Youth labour force participation rate, ages 15-24 (%) (modeled ILO estimate)",
    "SL.UEM.NEET.ZS": "Share of youth not in education, employment or training (NEET) (%)",
    "JI.EMP.AGRI.YG.ZS": "Employment in agriculture, ages 15-24 (% of employed youth 15-24; source values are fractions 0-1)",
    "NV.AGR.TOTL.ZS": "Agriculture, forestry and fishing, value added (% of GDP)",
    "SE.TER.ENRR": "Tertiary school enrolment (% gross)",
    "SE.XPD.TOTL.GD.ZS": "Government expenditure on education (% of GDP)",
    "EG.FEC.RNEW.ZS": "Renewable energy consumption (% of total final energy consumption)",
}


def collect_worldbank_round4():
    out_dir = os.path.join(BASE, "worldbank")
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for code, default_name in WB_NEW_INDICATORS.items():
        url = (
            f"https://api.worldbank.org/v2/country/TUR;NLD/indicator/{code}"
            "?format=json&date=2005:2024&per_page=1000"
        )
        d = curl_json(url)
        if len(d) < 2 or not d[1]:
            print(f"worldbank: no data for {code}")
            continue
        for r in d[1]:
            if r.get("value") is None:
                continue
            iso = r.get("countryiso3code") or r.get("country", {}).get("id", "")
            note = ""
            if code.startswith("JI."):
                note = "fraction 0-1; multiply by 100 for percent"
            rows.append({
                "indicator_code": code,
                "indicator_name": r["indicator"]["value"] or default_name,
                "country": r["country"]["value"],
                "country_iso3": iso,
                "year": int(r["date"]),
                "value": r["value"],
                "value_note": note,
            })
    rows.sort(key=lambda x: (x["indicator_code"], x["country_iso3"], x["year"]))
    path = os.path.join(
        out_dir, "wb_youth_rural_education_energy_TUR_NLD_2005-2024.csv"
    )
    cols = ["indicator_code", "indicator_name", "country", "country_iso3",
            "year", "value", "value_note"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"worldbank round4: {len(rows)} rows -> {path}")
    return rows


# ---------------------------------------------------------------------------
# 2. Zenodo: GAP irrigated dry-season cropping maps, Southeastern Anatolia
# ---------------------------------------------------------------------------
GAP_RECORD = 4287661
GAP_ZIP_SIZE = 55817352
GAP_ZIP_URL = f"https://zenodo.org/records/{GAP_RECORD}/files/gap_dsc.zip?download=1"
GAP_FILES = [
    "gap_dsc_frq.tif", "gap_dsc_fst.tif", "gap_dsc_pvl.tif",
    "gap_dsc_trd.tif", "gap_dsc_yrs.tif",
]


def collect_gap_irrigation():
    out_dir = os.path.join(BASE, "zenodo_southeast_anatolia_irrigation")
    os.makedirs(out_dir, exist_ok=True)
    zip_path = os.path.join(out_dir, "gap_dsc.zip")
    if not os.path.exists(zip_path) or os.path.getsize(zip_path) != GAP_ZIP_SIZE:
        print("gap_irrigation: downloading zip ...")
        curl_file(GAP_ZIP_URL, zip_path)
    if os.path.getsize(zip_path) != GAP_ZIP_SIZE:
        raise RuntimeError(
            f"gap_dsc.zip size {os.path.getsize(zip_path)} != {GAP_ZIP_SIZE}"
        )
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(out_dir)
    for name in GAP_FILES:
        p = os.path.join(out_dir, name)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            raise RuntimeError(f"missing extracted file: {name}")
    # Metadata from DataCite (the Zenodo API can be rate limited).
    meta_path = os.path.join(out_dir, "metadata.json")
    if not os.path.exists(meta_path):
        dc = curl_json(f"https://api.datacite.org/dois/10.5281/zenodo.{GAP_RECORD}")
        a = dc["data"]["attributes"]
        meta = {
            "source": "Zenodo",
            "record_id": GAP_RECORD,
            "doi": f"10.5281/zenodo.{GAP_RECORD}",
            "url": f"https://zenodo.org/records/{GAP_RECORD}",
            "title": a["titles"][0]["title"],
            "license": a.get("rightsList"),
            "publication_date": a.get("published"),
            "creators": [c.get("name") for c in a.get("creators", [])],
            "descriptions": a.get("descriptions"),
            "files": [{"key": "gap_dsc.zip", "size": GAP_ZIP_SIZE}],
            "download_date": "2026-12-22",
        }
        with open(meta_path, "w", encoding="utf-8") as fh:
            json.dump(meta, fh, indent=2)
    print(f"gap_irrigation: extracted {len(GAP_FILES)} GeoTIFFs -> {out_dir}")


# ---------------------------------------------------------------------------
# 3. CBS (Statistics Netherlands): youth labour market by region, 2005-2025
# ---------------------------------------------------------------------------
CBS_TABLE = "86444NED"
CBS_BASE = f"https://opendata.cbs.nl/ODataApi/odata/{CBS_TABLE}"
CBS_TITLE = "Arbeidsmarktsituatie jongeren (15 tot 27 jaar); regio (indeling 2026)"
CBS_TOTAL_FILTER = (
    "Onderwijsvolgend eq 'T001144' and Arbeidskenmerken eq 'T001095' "
    "and Uitkering eq 'T001410' and GeregistreerdWerkzoekendeBijUWV eq 'T001615'"
)
CBS_NEET_FILTER = (
    "Onderwijsvolgend eq '2020252' and Arbeidskenmerken eq '3000805' "
    "and Uitkering eq 'T001410' and GeregistreerdWerkzoekendeBijUWV eq 'T001615'"
)
REGION_PREFIX_LEVEL = {
    "NL": "country",
    "LD": "landsdeel",
    "PV": "provincie",
    "CR": "corop",
}
LEVEL_ORDER = {"country": 0, "landsdeel": 1, "provincie": 2, "corop": 3}


def collect_cbs_youth():
    out_dir = os.path.join(BASE, "cbs_nl")
    os.makedirs(out_dir, exist_ok=True)

    reg = curl_json(f"{CBS_BASE}/RegioS?$format=json&$top=1000")
    regions = {v["Key"].strip(): v["Title"].strip() for v in reg["value"]}

    def fetch(filter_expr):
        url = (f"{CBS_BASE}/TypedDataSet?$format=json&$filter="
               + urllib.parse.quote(filter_expr) + "&$top=20000")
        d = curl_json(url, timeout=90)
        if "odata.nextLink" in d:
            raise RuntimeError("CBS response was truncated (nextLink present)")
        out = {}
        for r in d.get("value", []):
            code = r["RegioS"].strip()
            if code[:2] not in REGION_PREFIX_LEVEL:
                continue  # skip municipalities, neighbourhoods and other codes
            year = int(r["Perioden"][:4])
            out[(code, year)] = r["Jongeren15Tot27Jaar_1"]
        return out

    totals = fetch(CBS_TOTAL_FILTER)
    neet_like = fetch(CBS_NEET_FILTER)
    keys = sorted(set(totals) | set(neet_like))
    rows = []
    for code, year in keys:
        total = totals.get((code, year))
        neet = neet_like.get((code, year))
        pct = None
        if total not in (None, 0) and neet is not None:
            pct = round(neet / total * 100, 2)
        level = REGION_PREFIX_LEVEL[code[:2]]
        rows.append({
            "region_code": code,
            "region_name": regions.get(code, ""),
            "region_level": level,
            "year": year,
            "youth_15_27_total": total,
            "not_in_education_not_working": neet,
            "not_in_education_not_working_pct": pct,
        })
    rows.sort(key=lambda x: (
        LEVEL_ORDER[x["region_level"]], x["region_code"], x["year"]
    ))
    path = os.path.join(
        out_dir, "cbs_youth_15_27_labour_region_2005-2025.csv"
    )
    cols = ["region_code", "region_name", "region_level", "year",
            "youth_15_27_total", "not_in_education_not_working",
            "not_in_education_not_working_pct"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    years = sorted(set(x["year"] for x in rows))
    meta = {
        "source": "Statistics Netherlands (CBS), StatLine open data",
        "table_id": CBS_TABLE,
        "table_title": CBS_TITLE,
        "table_url": f"https://opendata.cbs.nl/statline/#/CBS/nl/dataset/{CBS_TABLE}",
        "api_url": CBS_BASE,
        "license": "CC BY 4.0 (attribution: Statistics Netherlands / CBS)",
        "download_date": "2026-12-22",
        "geography": "Netherlands: country (NL01), 4 landsdelen (LD), 12 provinces (PV), 40 COROP regions (CR)",
        "years": [min(years), max(years)],
        "rows": len(rows),
        "filters": {
            "total_youth": CBS_TOTAL_FILTER,
            "not_in_education_not_working": CBS_NEET_FILTER,
        },
        "variables": {
            "youth_15_27_total": "Number of persons aged 15-27 in the region (CBS measure Jongeren15Tot27Jaar_1).",
            "not_in_education_not_working": "Number of persons aged 15-27 who do not follow formal education (Onderwijsvolgend 2020252) and are not in paid work (Arbeidskenmerken 3000805).",
            "not_in_education_not_working_pct": "not_in_education_not_working / youth_15_27_total x 100; NEET-like share derived by us, not an official CBS NEET rate.",
        },
        "notes": "CBS OData v3 API; no key required. Region keys are fixed-width in OData and stripped here. 2025 values are included as published by CBS.",
    }
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(f"cbs_youth: {len(rows)} rows, {len(years)} years -> {path}")
    return rows


def main():
    collect_worldbank_round4()
    collect_gap_irrigation()
    collect_cbs_youth()
    print("round 4 done")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
