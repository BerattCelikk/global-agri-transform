#!/usr/bin/env python3
"""Round 3 collection for GLOBAL AGRI-TRANSFORM (2026-12-22).

Adds:
- Eurostat NUTS 2 regional youth indicators for Turkiye and Netherlands:
  NEET, youth unemployment, and youth employment in agriculture.
- Zenodo 10.5281/zenodo.24845973 - Turkiye 66-site root-zone soil moisture
  and climate series (ERA5-Land 1958-2024 + daily ESA CCI soil moisture).
- Zenodo 10.5281/zenodo.14161809 - SensRes Turkiye and Netherlands subsets
  (soil observations + sensor/remote-sensing data).
- 4TU Autonomous Greenhouse Challenge, Second Edition (2019-2020,
  Bleiswijk, NL; CC0).

Run from the project root:  python3 datasets/collect_round3_data.py
"""

import json
import os
import shutil
import subprocess
import time
import urllib.parse
import zipfile

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
DATE_TAG = "2026-12-22"


def curl_bytes(url, timeout=300, retries=3):
    for i in range(retries):
        out = subprocess.run(
            ["curl", "-s", "-L", "-m", str(timeout), "-A", UA, url],
            capture_output=True,
        ).stdout
        if out and not out.lstrip().startswith(b"<html"):
            return out
        if i + 1 < retries:
            time.sleep(10 * (i + 1))
    return out


def curl_json(url, timeout=90):
    return json.loads(curl_bytes(url, timeout=timeout))


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. Eurostat NUTS 2 regional youth and employment data
# ---------------------------------------------------------------------------
TR_NUTS2 = [
    "TR10", "TR21", "TR22", "TR31", "TR32", "TR33", "TR41", "TR42", "TR51",
    "TR52", "TR61", "TR62", "TR63", "TR71", "TR72", "TR81", "TR82", "TR83",
    "TR90", "TRA1", "TRA2", "TRB1", "TRB2", "TRC1", "TRC2", "TRC3",
]
NL_NUTS2 = [
    "NL11", "NL12", "NL13", "NL21", "NL22", "NL23", "NL31", "NL32", "NL33",
    "NL34", "NL41", "NL42",
]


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
    d = curl_json(url, timeout=120)
    return d.get("label", dataset), jsonstat_to_df(d)


def collect_eurostat_regional():
    outdir = os.path.join(BASE, "eurostat")
    ensure_dir(outdir)
    geo = TR_NUTS2 + NL_NUTS2

    label, df = eurostat_fetch("edat_lfse_22", {
        "geo": geo, "sex": ["T", "M", "F"],
        "age": ["Y15-24", "Y15-29", "Y18-29"], "unit": "PC",
    })
    df = df[df["time"].astype(int) >= 2014].copy()
    df["dataset_label"] = label
    df.to_csv(os.path.join(outdir, "eurostat_neet_youth_nuts2_TUR_NLD_2014-2025.csv"), index=False)
    print("eurostat NUTS2 NEET rows:", len(df))

    label, df = eurostat_fetch("lfst_r_lfu3rt", {
        "geo": geo, "age": "Y15-24", "sex": ["T", "M", "F"],
        "isced11": "TOTAL", "unit": "PC",
    })
    df = df[df["time"].astype(int) >= 2014].copy()
    df["dataset_label"] = label
    df.to_csv(os.path.join(outdir, "eurostat_youth_unemployment_nuts2_TUR_NLD_2014-2025.csv"), index=False)
    print("eurostat NUTS2 youth unemployment rows:", len(df))

    label, df = eurostat_fetch("lfst_r_lfe2en2", {
        "geo": geo, "nace_r2": ["A", "TOTAL"], "age": ["Y15-24", "Y15-64"],
        "sex": "T", "unit": "THS_PER",
    })
    df = df[df["time"].astype(int) >= 2014].copy()
    df["dataset_label"] = label
    df.to_csv(os.path.join(outdir, "eurostat_employment_agri_youth_nuts2_TUR_NLD_2014-2025.csv"), index=False)
    print("eurostat NUTS2 agri/youth employment rows:", len(df))


# ---------------------------------------------------------------------------
# 2. Zenodo 24845973 - Turkiye root-zone soil moisture and climate series
# ---------------------------------------------------------------------------
ROOTZONE_RECORD = "24845973"


def collect_rootzone():
    outdir = os.path.join(BASE, "zenodo_turkiye_rootzone_soil_moisture")
    ensure_dir(outdir)
    d = curl_json(f"https://zenodo.org/api/records/{ROOTZONE_RECORD}")
    meta = {
        "title": d["metadata"]["title"],
        "source": "Zenodo (Version 1, built 2026-12-04)",
        "doi": d["doi"],
        "url": f"https://zenodo.org/records/{ROOTZONE_RECORD}",
        "license": (d["metadata"].get("license") or {}).get("id"),
        "download_date": DATE_TAG,
    }
    for f in d["files"]:
        key = f["key"]
        dest = os.path.join(outdir, key)
        need_dl = not os.path.exists(dest) or (
            key.endswith(".zip") and os.path.getsize(dest) != f["size"]
        )
        if need_dl:
            data = curl_bytes(
                f"https://zenodo.org/records/{ROOTZONE_RECORD}/files/{key}",
                timeout=300, retries=3,
            )
            with open(dest, "wb") as fh:
                fh.write(data)
        print("rootzone:", key, os.path.getsize(dest))
        time.sleep(1)
        if key.endswith(".zip") and not os.path.exists(os.path.join(outdir, "data_extracted")):
            with zipfile.ZipFile(dest) as zf:
                zf.extractall(os.path.join(outdir, "data_extracted"))
            print("rootzone: extracted")
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)


# ---------------------------------------------------------------------------
# 3. Zenodo 14161809 - SensRes Turkkiye and Netherlands subsets
# ---------------------------------------------------------------------------
SENSRES_RECORD = "14161809"
SENSRES_FILES = ("SensRes_Turkey.zip", "SensRes_The_Netherlands.zip")


def collect_sensres():
    outdir = os.path.join(BASE, "zenodo_sensres_turkiye_nl_soil")
    ensure_dir(outdir)
    d = curl_json(f"https://zenodo.org/api/records/{SENSRES_RECORD}")
    by_name = {f["key"]: f for f in d["files"]}
    for key in SENSRES_FILES:
        f = by_name[key]
        dest = os.path.join(outdir, key)
        if not os.path.exists(dest) or os.path.getsize(dest) != f["size"]:
            data = curl_bytes(
                f"https://zenodo.org/records/{SENSRES_RECORD}/files/{key}?download=1",
                timeout=180, retries=3,
            )
            with open(dest, "wb") as fh:
                fh.write(data)
        print("sensres:", key, os.path.getsize(dest))
        time.sleep(1)
    for zipname, sub in (("SensRes_Turkey.zip", "turkey"), ("SensRes_The_Netherlands.zip", "nl")):
        target = os.path.join(outdir, sub)
        if not os.path.exists(target):
            with zipfile.ZipFile(os.path.join(outdir, zipname)) as zf:
                zf.extractall(target)
            print("sensres: extracted", sub)
    meta = {
        "title": "SensRes dataset for downscaling soil maps - Turkiye and Netherlands subsets",
        "source": "Zenodo / EJP SOIL project (SensRes)",
        "doi": d["doi"],
        "url": f"https://zenodo.org/records/{SENSRES_RECORD}",
        "license": (d["metadata"].get("license") or {}).get("id"),
        "download_date": DATE_TAG,
    }
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)


# ---------------------------------------------------------------------------
# 4. 4TU Autonomous Greenhouse Challenge, Second Edition (2019)
# ---------------------------------------------------------------------------
AGC2_ARTICLE = "https://data.4tu.nl/v2/articles/12764777"


def collect_agc2():
    outdir = os.path.join(BASE, "4tu_autonomous_greenhouse_2019_nl")
    ensure_dir(outdir)
    d = curl_json(AGC2_ARTICLE)
    archive = os.path.join(outdir, "AutonomousGreenhouseChallenge_edition2.7z")
    for f in d.get("files", []):
        if f["name"].endswith(".7z"):
            if not os.path.exists(archive) or os.path.getsize(archive) != f["size"]:
                data = curl_bytes(f["download_url"], timeout=240, retries=3)
                with open(archive, "wb") as fh:
                    fh.write(data)
            print("agc2:", f["name"], f["size"])
    extract = os.path.join(outdir, "data_extracted")
    if not os.path.exists(extract):
        ensure_dir(extract)
        # macOS bsdtar and 7z can read .7z archives. p7zip is also supported.
        seven = shutil.which("7z") or shutil.which("7zz") or shutil.which("7za")
        if seven:
            subprocess.run([seven, "x", archive, "-o" + extract], check=True)
        else:
            subprocess.run(["tar", "-xf", archive, "-C", extract], check=True)
        print("agc2: extracted")
    meta = {
        "title": d.get("title"),
        "source": "4TU.ResearchData / Wageningen University & Research (Bleiswijk, NL)",
        "doi": d.get("doi"),
        "url": "https://data.4tu.nl/articles/dataset/Autonomous_Greenhouse_Challenge_Second_Edition_2019_/12764777",
        "license": d.get("license"),
        "download_date": DATE_TAG,
    }
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)


if __name__ == "__main__":
    collect_eurostat_regional()
    collect_rootzone()
    collect_sensres()
    collect_agc2()
    print("Round 3 collection done.")
