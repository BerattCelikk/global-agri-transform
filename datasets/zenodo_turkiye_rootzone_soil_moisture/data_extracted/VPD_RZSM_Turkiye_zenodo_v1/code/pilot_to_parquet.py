import os, glob, json, xarray as xr, pandas as pd, numpy as np
base = os.path.expandvars(r"%USERPROFILE%\Documents\VPD_SM_Causal_Turkiye\data")
raw = os.path.join(base, "raw", "pilot")
proc = os.path.join(base, "processed", "pilot")
os.makedirs(proc, exist_ok=True)
report = {}
for d in sorted(p for p in glob.glob(os.path.join(raw, "*")) if os.path.isdir(p)):
    site = os.path.basename(d)
    frames, units, grid = [], {}, set()
    for f in sorted(glob.glob(os.path.join(d, "*.nc"))):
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
    out = os.path.join(proc, f"{site}_hourly.parquet")
    lat, lon = sorted(grid)[0]
    df.attrs = {}
    import pyarrow as pa, pyarrow.parquet as pq
    tbl = pa.Table.from_pandas(df, preserve_index=False)
    meta = dict(tbl.schema.metadata or {})
    meta[b"era5land"] = json.dumps({"site": site, "grid_lat": lat, "grid_lon": lon, "units": units}).encode()
    pq.write_table(tbl.replace_schema_metadata(meta), out, compression="zstd")
    report[site] = {
        "variables": [c for c in df.columns if c != "time"],
        "units": units,
        "first": str(df["time"].iloc[0]), "last": str(df["time"].iloc[-1]),
        "rows": len(df),
        "dup_times": int(df["time"].duplicated().sum()),
        "nan": {c: int(df[c].isna().sum()) for c in df.columns if c != "time"},
        "grid": sorted(grid),
        "parquet_bytes": os.path.getsize(out),
    }
    print(site, "done", flush=True)
with open(os.path.join(proc, "pilot_qc_report.json"), "w") as fh:
    json.dump(report, fh, indent=1)
print(json.dumps(report, indent=1))
