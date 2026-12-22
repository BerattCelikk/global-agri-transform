r"""Deviation 2026-11-29 (logs\protocol_deviation_2026-11-29.md): fetch, via CEDA OPeNDAP, the 3x3
CCI cells around the tie-break cell of the 5 coastal points, for every v09.2 daily file. One request
per day for a box covering all five neighbourhoods. Resumable by year.

Usage: py scripts\cci_fetch_coastal.py <project_root>
"""
import sys, re, json, time, logging, threading, datetime, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd

ROOT = Path(sys.argv[1])
BASE_DIR = "https://dap.ceda.ac.uk/neodc/esacci/soil_moisture/data/daily_files/COMBINED/v09.2/"
BASE_DAP = "https://dap.ceda.ac.uk/thredds/dodsC/neodc/esacci/soil_moisture/data/daily_files/COMBINED/v09.2/"
EXT = ROOT / "data" / "raw" / "cci" / "extract_coastal"; EXT.mkdir(parents=True, exist_ok=True)
LOG = ROOT / "logs" / "cci_coastal_fetch.log"
VARS = ["sm", "flag", "sm_uncertainty", "dnflag", "mode", "sensor"]
POINTS = ["CROP_38.6_27.0", "FORE_36.2_29.7", "FORE_40.8_40.2", "FORE_36.3_35.9", "GRAS_39.3_26.3"]
WORKERS, RETRIES = 3, 4

logging.basicConfig(filename=LOG, level=logging.INFO, format="%(asctime)s\t%(message)s")
lock = threading.Lock()


def log(m):
    with lock:
        logging.info(m); print(m, flush=True)


cells = pd.read_csv(ROOT / "data" / "processed" / "cci" / "cci_cells.csv").set_index("point_id")
lat_idx = lambda la: int(round((89.875 - la) / 0.25))
lon_idx = lambda lo: int(round((lo + 179.875) / 0.25))
targets = []          # (point_id, cand_lat, cand_lon)
for p in POINTS:
    clat, clon = cells.at[p, "cell_lat"], cells.at[p, "cell_lon"]
    for dl in (-0.25, 0, 0.25):
        for dn in (-0.25, 0, 0.25):
            targets.append((p, round(clat + dl, 3), round(clon + dn, 3)))
I0 = min(lat_idx(t[1]) for t in targets); I1 = max(lat_idx(t[1]) for t in targets)
J0 = min(lon_idx(t[2]) for t in targets); J1 = max(lon_idx(t[2]) for t in targets)
CONSTRAINT = ",".join(f"{v}[0][{I0}:{I1}][{J0}:{J1}]" for v in VARS)


def get(url):
    last = None
    for a in range(RETRIES + 1):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode()
        except Exception as e:
            last = e
            if a < RETRIES:
                time.sleep(15 * 2 ** a)
    raise RuntimeError(repr(last))


def parse(txt):
    out = {}
    for v in VARS:
        m = re.search(rf"^{v}\.{v}\[1\]\[(\d+)\]\[(\d+)\]\n(.*?)\n\n", txt, re.S | re.M)
        nl, nn = int(m.group(1)), int(m.group(2))
        arr = np.full((nl, nn), np.nan)
        for line in m.group(3).strip().splitlines():
            k = int(re.match(r"\[0\]\[(\d+)\]", line).group(1))
            arr[k] = [float(x) for x in line.split(",")[1:]]
        la = re.search(rf"^{v}\.lat\[\d+\]\n(.*?)\n", txt, re.M).group(1)
        lo = re.search(rf"^{v}\.lon\[\d+\]\n(.*?)\n", txt, re.M).group(1)
        out[v] = (arr, np.array([float(x) for x in la.split(",")]), np.array([float(x) for x in lo.split(",")]))
    return out


def one(year, fn):
    date = pd.Timestamp(re.search(r"COMBINED-(\d{8})", fn).group(1))
    data = parse(get(f"{BASE_DAP}{year}/{fn}.ascii?{CONSTRAINT}"))
    rows = []
    for p, la, lo in targets:
        r = {"date": date, "point_id": p, "cand_lat": la, "cand_lon": lo}
        for v in VARS:
            arr, lats, lons = data[v]
            i = int(np.abs(lats - la).argmin()); j = int(np.abs(lons - lo).argmin())
            assert abs(lats[i] - la) < 1e-3 and abs(lons[j] - lo) < 1e-3
            x = arr[i, j]
            r[v] = np.nan if x == -9999 else x
        rows.append(r)
    return rows


def list_year(y):
    html = get(f"{BASE_DIR}{y}/")
    return sorted(set(re.findall(r"ESACCI-SOILMOISTURE-L3S-SSMV-COMBINED-\d{14}-fv09\.2\.nc", html)))


if __name__ == "__main__":
    log(f"START\tbox lat[{I0}:{I1}] lon[{J0}:{J1}]\tcandidates={len(targets)}")
    for y in range(1978, 2025):
        if (EXT / f"{y}.parquet").exists():
            continue
        files = list_year(y); rows, failed = [], []

        def job(fn):
            try:
                return one(y, fn)
            except Exception as e:
                failed.append(fn); log(f"FAIL\t{fn}\t{repr(e)[:300]}"); return []

        with ThreadPoolExecutor(WORKERS) as ex:
            for r in ex.map(job, files):
                rows.extend(r)
        df = pd.DataFrame(rows)
        df.to_parquet(EXT / (f"{y}.parquet" if not failed else f"{y}_partial.parquet"), index=False)
        log(f"YEAR\t{y}\tfiles={len(files)}\tfailed={len(failed)}")
    log("END")
