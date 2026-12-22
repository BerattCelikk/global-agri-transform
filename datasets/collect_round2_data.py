#!/usr/bin/env python3
"""Round 2 collection for GLOBAL AGRI-TRANSFORM (2026-12-22).

Adds the remaining high-relevance TR/NL sources found after round 1:
- MEDWATERICE Bafra Valley (Samsun, Turkiye) 2019-2021 rice irrigation trials
  (University of Milan Dataverse, CC0).
- DANS Twente profile soil moisture and temperature network (Netherlands,
  CC BY 4.0) - selected subset of the 7 GB deposit.
- 4TU Autonomous Greenhouse Challenge, First Edition 2018 (Bleiswijk, NL, CC0).
- 4TU greenhouse drip irrigation experiment 2016 (NL, CC BY-SA 4.0).

Run from the project root:  python3 datasets/collect_round2_data.py
"""

import json
import os
import subprocess
import time
import urllib.parse

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
DATE_TAG = "2026-12-22"


def curl(url, dest=None, timeout=180):
    cmd = ["curl", "-s", "-L", "-m", str(timeout), "-A", UA]
    if dest:
        cmd += [url, "-o", dest]
        subprocess.run(cmd, check=True)
        return None
    out = subprocess.run(cmd + [url], capture_output=True, check=True).stdout
    return out


def curl_json(url, timeout=120):
    return json.loads(curl(url, timeout=timeout).decode("utf-8"))


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. MEDWATERICE Bafra Valley, Turkiye
# ---------------------------------------------------------------------------
BAFRA = {
    "2019": "doi:10.13130/RD_UNIMI/XJZECJ",
    "2020": "doi:10.13130/RD_UNIMI/CAKM7U",
    "2021": "doi:10.13130/RD_UNIMI/LLAQ5P",
}


def collect_bafra():
    base = os.path.join(BASE, "medwaterice_bafra_turkey")
    for year, pid in BAFRA.items():
        url = (
            "https://dataverse.unimi.it/api/datasets/:persistentId/"
            "?persistentId=" + urllib.parse.quote(pid)
        )
        d = curl_json(url)
        lv = d["data"]["latestVersion"]
        outdir = os.path.join(base, year)
        ensure_dir(outdir)
        meta = {
            "persistentId": pid,
            "doi": d["data"]["persistentUrl"],
            "license": lv.get("license"),
            "download_date": DATE_TAG,
            "files": [],
        }
        for f in lv.get("files", []):
            df = f["dataFile"]
            fname = df["filename"].replace("/", "_")
            dest = os.path.join(outdir, fname)
            if not os.path.exists(dest) or os.path.getsize(dest) != df["filesize"]:
                curl(
                    f"https://dataverse.unimi.it/api/access/datafile/{df['id']}",
                    dest=dest,
                    timeout=120,
                )
            meta["files"].append({
                "filename": df["filename"],
                "size": df["filesize"],
                "id": df["id"],
            })
            print(f"bafra {year}: {fname} ({df['filesize']} bytes)")
            time.sleep(0.3)
        with open(os.path.join(outdir, "metadata.json"), "w") as fh:
            json.dump(meta, fh, indent=2)


# ---------------------------------------------------------------------------
# 2. DANS Twente profile soil moisture (selected subset)
# ---------------------------------------------------------------------------
TWENTE_DOI = "doi:10.17026/DANS-ZNJ-WYG5"
TWENTE_API = (
    "https://phys-techsciences.datastations.nl/api/datasets/:persistentId/"
    "?persistentId=" + urllib.parse.quote(TWENTE_DOI)
)
TWENTE_FILES = [
    "Twente_network_locations.ods",
    "Twente_intensive_measurements_SM_2016.ods",
    "Twente_intensive_measurements_SM_2017.ods",
    "Field measured_soil moisture data_2015.ods",
    "gravimetric_measurement_2009.ods",
    "Gravimetric_measurements.ods",
    "Gravimetric VS Thetaprob14-10-2015.ods",
    "thetaprobe_measurements_2009.ods",
    "essd-2022-90- readme_TwenteDataset_v2 - clean copy.pdf",
    "ITCSM_Hupsel_cd.csv",
    "ITCSM_01_cd.csv",
    "ITCSM_01_fg.csv",
]


def collect_twente():
    outdir = os.path.join(BASE, "dans_twente_soil_moisture")
    ensure_dir(outdir)
    d = curl_json(TWENTE_API)
    lv = d["data"]["latestVersion"]
    by_name = {f["dataFile"]["filename"]: f["dataFile"] for f in lv["files"]}
    meta = {
        "title": "Twelve years profile soil moisture and temperature measurements in Twente, the Netherlands",
        "source": "DANS Data Station Physical and Technical Sciences (DataverseNL) / University of Twente (ITC)",
        "doi": TWENTE_DOI,
        "url": "https://doi.org/10.17026/dans-znj-wyg5",
        "license": lv.get("license"),
        "citation": "van der Velde, R., Benninga, H. F., Retsios, B., Vermunt, P. C., & Salama, M. S. (2022). Twelve years profile soil moisture and temperature measurements in Twente, the Netherlands. DANS. https://doi.org/10.17026/dans-znj-wyg5",
        "companion_paper": "van der Velde et al. (2023), Earth System Science Data 15, 1889-1910, https://doi.org/10.5194/essd-15-1889-2023",
        "download_date": DATE_TAG,
        "subset_note": (
            "Full deposit is 7.0 GB (874 files, 20 stations). This folder "
            "contains selected calibrated series, quality flags, locations, "
            "field campaign data and readme; other stations at the DOI."
        ),
        "files_selected": TWENTE_FILES,
        "source_record_files": len(lv["files"]),
    }
    for name in TWENTE_FILES:
        src = by_name.get(name)
        if not src:
            print("twente: missing in record:", name)
            continue
        dest_name = (
            "essd_TwenteDataset_readme.pdf"
            if name.startswith("essd-2022-90")
            else name
        )
        dest = os.path.join(outdir, dest_name)
        if not os.path.exists(dest) or os.path.getsize(dest) != src["filesize"]:
            curl(
                f"https://phys-techsciences.datastations.nl/api/access/datafile/{src['id']}",
                dest=dest,
            )
        print(f"twente: {dest_name} ({src['filesize']} bytes)")
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)


# ---------------------------------------------------------------------------
# 3. 4TU Autonomous Greenhouse Challenge (2018, Bleiswijk, NL)
# ---------------------------------------------------------------------------
AGC_URL = "https://data.4tu.nl/v2/articles/12717758"


def collect_autonomous_greenhouse():
    outdir = os.path.join(BASE, "4tu_autonomous_greenhouse_nl")
    ensure_dir(outdir)
    d = curl_json(AGC_URL)
    meta = {
        "title": d.get("title"),
        "doi": d.get("doi"),
        "license": d.get("license"),
        "url": "https://data.4tu.nl/articles/dataset/Autonomous_Greenhouse_Challenge_First_Edition_2018_/12717758",
        "download_date": DATE_TAG,
        "content": (
            "5-minute greenhouse climate, outside weather, irrigation, production "
            "and resource data for six 96 m2 glasshouse compartments (5 teams and "
            "a reference grower compartment), cucumber production, Bleiswijk, 2018."
        ),
    }
    zpath = os.path.join(
        outdir, "Autonomous_Greenhouse_Challenge_1st_edition_2018_data.zip"
    )
    for f in d.get("files", []):
        if f["name"] == "data.zip":
            if not os.path.exists(zpath) or os.path.getsize(zpath) != f["size"]:
                curl(f["download_url"], dest=zpath, timeout=180)
            print("agc: data.zip", f["size"], "bytes")
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    extract = os.path.join(outdir, "data_extracted")
    if os.path.exists(zpath) and not os.path.exists(extract):
        import zipfile
        with zipfile.ZipFile(zpath) as zf:
            zf.extractall(extract)
        print("agc: extracted to data_extracted/")


# ---------------------------------------------------------------------------
# 4. 4TU greenhouse drip irrigation experiment 2016
# ---------------------------------------------------------------------------
DRIP_ARTICLE = "https://data.4tu.nl/v2/articles/12708971"


def collect_drip_irrigation():
    outdir = os.path.join(BASE, "4tu_greenhouse_drip_irrigation_nl")
    ensure_dir(outdir)
    d = curl_json(DRIP_ARTICLE)
    meta = {
        "title": d.get("title"),
        "doi": d.get("doi"),
        "license": d.get("license"),
        "url": "https://data.4tu.nl/datasets/50df4b5d-1a0e-4311-b361-cb2b58ff6ef8/2",
        "download_date": DATE_TAG,
        "content": (
            "5-minute climate, irrigation, rainwater intake and drain data for a "
            "greenhouse drip-irrigation experiment, 30-05-2016 to 07-06-2016, NL."
        ),
    }
    for f in d.get("files", []):
        dest = os.path.join(outdir, f["name"].replace(" ", "_"))
        if not os.path.exists(dest) or os.path.getsize(dest) != f["size"]:
            curl(f["download_url"], dest=dest, timeout=120)
        print("drip:", f["name"], f["size"], "bytes")
    with open(os.path.join(outdir, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)


if __name__ == "__main__":
    collect_bafra()
    collect_twente()
    collect_autonomous_greenhouse()
    collect_drip_irrigation()
    print("Round 2 collection done.")
