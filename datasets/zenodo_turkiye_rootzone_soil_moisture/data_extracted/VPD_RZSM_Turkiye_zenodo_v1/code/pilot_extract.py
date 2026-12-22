import zipfile, os, glob, xarray as xr
raw = os.path.expandvars(r"%USERPROFILE%\Documents\VPD_SM_Causal_Turkiye\data\raw\pilot")
for z in sorted(glob.glob(os.path.join(raw, "*.nc"))):
    site = os.path.basename(z).split("_p0")[0] + "_p0"
    d = os.path.join(raw, site)
    os.makedirs(d, exist_ok=True)
    with zipfile.ZipFile(z) as zf:
        for m in zf.namelist():
            # guard against path traversal
            name = os.path.basename(m)
            if not name.endswith(".nc"):
                continue
            target = os.path.join(d, name)
            if not os.path.exists(target):
                with zf.open(m) as src, open(target, "wb") as dst:
                    dst.write(src.read())
    print("extracted", site, len(os.listdir(d)))
# inspect one
d = os.path.join(raw, "KONYA_CROP_p0")
for f in sorted(os.listdir(d)):
    ds = xr.open_dataset(os.path.join(d, f))
    print("==", f)
    print(ds)
    ds.close()
