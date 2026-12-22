"""Batch 1: download ERA5-Land point time series for the 60 pre-registered points, then convert each
to an hourly parquet (same conversion as the pilot). Resumable: a point whose ZIP is valid is not
downloaded again, and a point whose parquet exists is not converted again.
Never reads the CDS key itself: cdsapi.Client() does that.

Usage: py scripts\batch1_download.py <project_root>
"""
import sys, os, time, json, zipfile, logging, threading, datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
POINTS = ROOT / "data" / "points_batch1.csv"
RAW = ROOT / "data" / "raw" / "batch1"
PROC = ROOT / "data" / "processed" / "batch1"
LOG = ROOT / "logs" / "batch1_download.log"
STATUS = ROOT / "logs" / "batch1_status.json"
for p in (RAW, PROC, LOG.parent):
    p.mkdir(parents=True, exist_ok=True)

VARS = ["2m_temperature", "2m_dewpoint_temperature", "surface_pressure", "total_precipitation",
        "surface_solar_radiation_downwards", "volumetric_soil_water_level_1",
        "volumetric_soil_water_level_2", "volumetric_soil_water_level_3",
        "volumetric_soil_water_level_4", "10m_u_component_of_wind", "10m_v_component_of_wind",
        "snowfall", "snow_depth"]
MAX_WORKERS = 3
RETRIES = 3            # retries after the first attempt
COORD_TOL = 0.06

logging.basicConfig(filename=LOG, level=logging.INFO, format="%(asctime)s\t%(message)s")
logging.getLogger("cdsapi").setLevel(logging.WARNING)
lock = threading.Lock()
status = json.loads(STATUS.read_text()) if STATUS.exists() else {}


def save_status():
    with lock:
        STATUS.write_text(json.dumps(status, indent=1))


def log(point, start, end, size, st, extra=""):
    msg = f"{point}\tstart={start}\tend={end}\tsize={size}\tstatus={st}"
    if extra:
        msg += f"\t{extra}"
    with lock:
        logging.info(msg)
        print(msg, flush=True)


def zip_ok(path):
    try:
        if not path.exists() or path.stat().st_size == 0 or not zipfile.is_zipfile(path):
            return False
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if n.endswith(".nc")]
            return len(names) >= 6 and z.testzip() is None
    except Exception:
        return False


def download(pid, lat, lon):
    target = RAW / f"{pid}.zip"
    if zip_ok(target):
        return "skipped_valid_zip"
    import cdsapi
    part = RAW / f"{pid}.zip.part"
    last_err = None
    for attempt in range(RETRIES + 1):
        t0 = datetime.datetime.now().isoformat(timespec="seconds")
        try:
            c = cdsapi.Client(quiet=True, progress=False)
            c.retrieve("reanalysis-era5-land-timeseries",
                       {"variable": VARS, "location": {"longitude": lon, "latitude": lat},
                        "date": ["1958-01-01/2024-12-31"], "data_format": "netcdf"}).download(str(part))
            os.replace(part, target)
            if not zip_ok(target):
                raise RuntimeError("downloaded file is not a valid ZIP with >=6 NetCDF files")
            log(pid, t0, datetime.datetime.now().isoformat(timespec="seconds"), target.stat().st_size,
                "downloaded", f"attempt={attempt + 1}")
            return "downloaded"
        except Exception as e:
            last_err = repr(e)
            log(pid, t0, datetime.datetime.now().isoformat(timespec="seconds"), 0, "attempt_failed",
                f"attempt={attempt + 1}\terror={last_err[:500]}")
            if attempt < RETRIES:
                time.sleep(60 * 2 ** attempt)     # 1, 2, 4 min
    raise RuntimeError(last_err)


def to_parquet(pid, lat, lon):
    """Same conversion as the pilot: extract, merge on time, float32, time in UTC, zstd."""
    import xarray as xr, pyarrow as pa, pyarrow.parquet as pq
    out = PROC / f"{pid}_hourly.parquet"
    folder = RAW / pid
    folder.mkdir(exist_ok=True)
    with zipfile.ZipFile(RAW / f"{pid}.zip") as zf:
        for m in zf.namelist():
            name = os.path.basename(m)          # no paths from inside the archive
            if name.endswith(".nc") and not (folder / name).exists():
                with zf.open(m) as src, open(folder / name, "wb") as dst:
                    dst.write(src.read())
    frames, units, grid = [], {}, set()
    for f in sorted(folder.glob("*.nc")):
        with xr.open_dataset(f) as ds:
            grid.add((round(float(ds.latitude), 4), round(float(ds.longitude), 4)))
            for v in ds.data_vars:
                units[v] = ds[v].attrs.get("units", "")
            df = ds[list(ds.data_vars)].to_dataframe()
            df = df.drop(columns=[c for c in ("latitude", "longitude") if c in df.columns])
            frames.append(df)
    df = pd.concat(frames, axis=1, join="outer").sort_index()
    df.index.name = "time"
    df = df.astype("float32").reset_index()
    df["time"] = pd.to_datetime(df["time"]).dt.tz_localize("UTC")
    glat, glon = sorted(grid)[0]
    tbl = pa.Table.from_pandas(df, preserve_index=False)
    meta = dict(tbl.schema.metadata or {})
    meta[b"era5land"] = json.dumps({"site": pid, "grid_lat": glat, "grid_lon": glon,
                                    "req_lat": lat, "req_lon": lon, "units": units}).encode()
    pq.write_table(tbl.replace_schema_metadata(meta), out, compression="zstd")
    dlat, dlon = abs(glat - lat), abs(glon - lon)
    return {"grid_lat": glat, "grid_lon": glon, "n_grid_sets": len(grid),
            "coord_flag": bool(dlat > COORD_TOL or dlon > COORD_TOL),
            "rows": len(df), "dup_times": int(df["time"].duplicated().sum()),
            "n_nan": int(df.drop(columns="time").isna().sum().sum()),
            "first": str(df["time"].iloc[0]), "last": str(df["time"].iloc[-1]),
            "variables": [c for c in df.columns if c != "time"],
            "parquet_bytes": out.stat().st_size}


def work(row):
    pid, lat, lon = row.point_id, float(row.lat), float(row.lon)
    try:
        dl = download(pid, lat, lon)
    except Exception as e:
        status[pid] = {"status": "download_failed", "error": str(e)[:500]}
        save_status()
        return pid, "download_failed"
    if (PROC / f"{pid}_hourly.parquet").exists() and status.get(pid, {}).get("status") == "ok":
        return pid, "already_processed"
    try:
        info = to_parquet(pid, lat, lon)
        status[pid] = {"status": "ok", "download": dl, "req_lat": lat, "req_lon": lon, **info}
        log(pid, "", "", info["parquet_bytes"], "processed",
            f"grid={info['grid_lat']},{info['grid_lon']}\tcoord_flag={info['coord_flag']}")
    except Exception as e:
        status[pid] = {"status": "process_failed", "error": repr(e)[:500]}
        log(pid, "", "", 0, "process_failed", repr(e)[:500])
    save_status()
    return pid, status[pid]["status"]


if __name__ == "__main__":
    pts = pd.read_csv(POINTS)
    log("ALL", datetime.datetime.now().isoformat(timespec="seconds"), "", 0, "batch_start", f"n_points={len(pts)}")
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(work, r) for r in pts.itertuples(index=False)]
        for f in as_completed(futs):
            f.result()
    ok = sum(1 for v in status.values() if v.get("status") == "ok")
    failed = sorted(k for k, v in status.items() if v.get("status") != "ok")
    log("ALL", "", datetime.datetime.now().isoformat(timespec="seconds"), 0, "batch_end",
        f"ok={ok}\tfailed={len(failed)}\t{','.join(failed)}")
