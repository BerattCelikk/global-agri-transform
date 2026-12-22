r"""Download ESA CCI SM COMBINED v09.2 daily files from the CEDA open archive, extract the 66 point
cells, delete each global file after extraction. Resumable by year.

Usage: py scripts\cci_download.py <project_root>
"""
import sys, os, re, json, time, logging, threading, datetime, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "https://dap.ceda.ac.uk/neodc/esacci/soil_moisture/data/daily_files/COMBINED/v09.2/"
YEARS = [int(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(1978, 2025)
TMP = ROOT / "data" / "raw" / "cci" / "tmp"
EXT = ROOT / "data" / "raw" / "cci" / "extract"
OUT = ROOT / "data" / "processed" / "cci"
LOG = ROOT / "logs" / "cci_download.log"
PROG = ROOT / "logs" / "cci_progress.json"
for p in (TMP, EXT, OUT, LOG.parent):
    p.mkdir(parents=True, exist_ok=True)
VARS = ["sm", "flag", "sm_uncertainty", "dnflag", "mode", "sensor"]
WORKERS, RETRIES = 3, 3

logging.basicConfig(filename=LOG, level=logging.INFO, format="%(asctime)s\t%(message)s")
lock = threading.Lock()


def log(msg):
    with lock:
        logging.info(msg)
        print(msg, flush=True)


def points():
    b = pd.read_csv(ROOT / "data" / "points_batch1.csv")[["point_id", "lat", "lon", "lc_class", "stratum"]]
    qc = json.loads((ROOT / "data" / "processed" / "pilot" / "pilot_qc_report.json").read_text())
    cls = {"KONYA": "cropland", "HARRAN": "cropland", "TRAKYA": "cropland",
           "YENICE": "forest", "TOROS": "forest", "ARDAHAN": "grass_shrub"}
    rows = [{"point_id": k, "lat": v["grid"][0][0], "lon": v["grid"][0][1],
             "lc_class": cls[k.split("_")[0]], "stratum": "pilot"} for k, v in qc.items()]
    return pd.concat([b, pd.DataFrame(rows)], ignore_index=True)


def fetch(url, dest):
    last = None
    for a in range(RETRIES + 1):
        try:
            with urllib.request.urlopen(url, timeout=120) as r, open(dest, "wb") as f:
                f.write(r.read())
            return
        except Exception as e:
            last = e
            if a < RETRIES:
                time.sleep(20 * 2 ** a)
    raise RuntimeError(repr(last))


def list_year(y):
    for a in range(RETRIES + 1):
        try:
            html = urllib.request.urlopen(f"{BASE}{y}/", timeout=120).read().decode()
            return sorted(set(re.findall(r"ESACCI-SOILMOISTURE-L3S-SSMV-COMBINED-\d{14}-fv09\.2\.nc", html)))
        except Exception as e:
            if a == RETRIES:
                raise
            time.sleep(20 * 2 ** a)


def main():
    import xarray as xr
    pts = points()
    # nearest cell (grid is regular 0.25 deg, centres at x.125 etc.); verified against the first file
    grid_info = None
    years_done = {int(p.stem) for p in EXT.glob("*.parquet")}
    files_by_year = {}
    for y in YEARS:
        if y not in years_done:
            files_by_year[y] = list_year(y)
    total = sum(len(v) for v in files_by_year.values())
    log(f"START\tyears_todo={len(files_by_year)}\tfiles_todo={total}\tyears_done={sorted(years_done)}")
    done_count = 0
    for y, files in files_by_year.items():
        recs, failed = [], []

        def one(fn):
            tmp = TMP / fn
            try:
                fetch(f"{BASE}{y}/{fn}", tmp)
                with _nc_lock, xr.open_dataset(tmp) as ds:      # HDF5 reads serialised
                    nonlocal_grid(ds)
                    sub = ds[VARS].isel(time=0, lat=xr.DataArray(LAT_IDX, dims="p"),
                                        lon=xr.DataArray(LON_IDX, dims="p")).load()
                    date = pd.Timestamp(ds.time.values[0]).normalize()
                d = pd.DataFrame({v: sub[v].values for v in VARS})
                d.insert(0, "point_id", pts.point_id.values)
                d.insert(0, "date", date)
                return d
            except Exception as e:
                failed.append(fn)
                log(f"FAIL\t{fn}\t{repr(e)[:300]}")
                return None
            finally:
                try:
                    tmp.unlink()
                except FileNotFoundError:
                    pass

        with ThreadPoolExecutor(WORKERS) as ex:
            for d in ex.map(one, files):
                if d is not None:
                    recs.append(d)
        if recs:
            yr = pd.concat(recs, ignore_index=True)
            yr["sensor"] = yr["sensor"].astype("float64")
            if not failed:
                yr.to_parquet(EXT / f"{y}.parquet")
            else:
                yr.to_parquet(EXT / f"{y}_partial.parquet")
        done_count += len(files)
        log(f"YEAR\t{y}\tfiles={len(files)}\tok={len(recs)}\tfailed={len(failed)}\t{','.join(failed)}")
        PROG.write_text(json.dumps({"last_year": y, "files_done_this_run": done_count, "files_todo": total,
                                    "time": datetime.datetime.now().isoformat(timespec="seconds")}))
    # assemble per-point daily files from complete years
    parts = [pd.read_parquet(p) for p in sorted(EXT.glob("*.parquet")) if "_partial" not in p.stem]
    allp = pd.concat(parts, ignore_index=True).sort_values(["point_id", "date"])
    for pid, g in allp.groupby("point_id"):
        g.drop(columns="point_id").to_parquet(OUT / f"{pid}_cci_daily.parquet", index=False)
    partial = sorted(p.stem for p in EXT.glob("*_partial.parquet"))
    log(f"END\tpoints={allp.point_id.nunique()}\tdays={allp.date.nunique()}\tpartial_years={partial}")


LAT_IDX = LON_IDX = None
_grid_lock = threading.Lock()
_nc_lock = threading.Lock()


def nonlocal_grid(ds):
    """Compute the nearest-cell indices once, from the first opened file, and log the cells."""
    global LAT_IDX, LON_IDX
    with _grid_lock:
        if LAT_IDX is not None:
            return
        pts = points()
        lats, lons = ds.lat.values, ds.lon.values
        li = np.array([int(np.abs(lats - a).argmin()) for a in pts.lat])
        lo = np.array([int(np.abs(lons - b).argmin()) for b in pts.lon])
        cells = pts.copy()
        cells["cell_lat"] = lats[li]; cells["cell_lon"] = lons[lo]
        dlat = cells.cell_lat - cells.lat; dlon = cells.cell_lon - cells.lon
        cells["dist_deg"] = np.sqrt(dlat ** 2 + dlon ** 2)
        cells["dist_km"] = np.sqrt((dlat * 111.2) ** 2 + (dlon * 111.2 * np.cos(np.radians(cells.lat))) ** 2)
        cells.to_csv(OUT / "cci_cells.csv", index=False)
        log(f"CELLS\tn={len(cells)}\tmax_dist_km={cells.dist_km.max():.1f}\tunique_cells={cells[['cell_lat','cell_lon']].drop_duplicates().shape[0]}")
        LAT_IDX, LON_IDX = li, lo


if __name__ == "__main__":
    main()
