r"""(B) Climate / land-cover model, spec logs\prereg_2026-11-29_climate_lc_and_cci_sample.md.
Outcome: batch-1 ERA5-Land RZSM standardised effect (B_primary, linear+lightgbm). Predictors: lc_class
(cropland reference), z mean VPD, z mean P, z mean RZSM, z elevation (ERA5-Land orography).
Models: lc only; lc + climate. WLS (1/se_std^2) and OLS, HC3 SEs. Primary h = 2, 4; all h supplementary.

Usage: py scripts\climate_lc_model.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, xarray as xr
import statsmodels.formula.api as smf

root = Path(sys.argv[1])
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; START, END = "1958-01-01", "2024-12-31"
T = root / "results" / "tables"
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")
E = pd.read_csv(T / "batch1_dml_E1B.csv")
E = E[(E.spec == "B_primary") & (E.learner == "linear+lightgbm")].copy()

oro = xr.open_dataset(root / "data" / "raw" / "static" / "geo_1279l4_0.1x0.1.grib2_v4_unpack.nc")["z"].isel(time=0)
rows = []
for pid in pts.index:
    w = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet").loc[START:END]
    elev = float(oro.sel(latitude=pts.at[pid, "lat"], longitude=pts.at[pid, "lon"] % 360, method="nearest")) / 9.80665
    clim = {"mean_VPD": w["VPD_abs"].mean(), "mean_P": w["P_abs"].mean(), "mean_RZSM": w["RZSM_abs"].mean(), "elevation_m": elev}
    for hh in sorted(E.h.unique()):
        base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in ["P", "SSRD", "WS", "VPD"] for k in range(1, hh + 1)}, index=w.index)
        des = base.join(fut).dropna()
        r = E[(E.point_id == pid) & (E.h == hh)].iloc[0]
        assert int(r.n) == len(des), (pid, hh, r.n, len(des))      # same estimation rows as the batch-1 fit
        f = (des["D"].std() / 0.1) / des["Y"].std()
        rows.append({"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "h": hh, "theta": r.theta, "se_hac": r.se_hac,
                     "std_effect": r.theta * f, "se_std": r.se_hac * f, **clim})
X = pd.DataFrame(rows)
for c in ["mean_VPD", "mean_P", "mean_RZSM", "elevation_m"]:
    per_point = X.drop_duplicates("point_id")[c]
    X["z_" + c] = (X[c] - per_point.mean()) / per_point.std()
X.to_csv(T / "climate_lc_model_inputs.csv", index=False)

FORMULAS = {"lc_only": "std_effect ~ C(lc_class, Treatment('cropland'))",
            "lc_plus_climate": "std_effect ~ C(lc_class, Treatment('cropland')) + z_mean_VPD + z_mean_P + z_mean_RZSM + z_elevation_m"}
out = []
for hh in sorted(X.h.unique()):
    d = X[X.h == hh]
    for mname, fml in FORMULAS.items():
        for est in ["WLS", "OLS"]:
            m = (smf.wls(fml, d, weights=1 / d.se_std ** 2) if est == "WLS" else smf.ols(fml, d)).fit(cov_type="HC3")
            ci = m.conf_int()
            for term in m.params.index:
                out.append({"h": hh, "primary_h": hh in (2, 4), "model": mname, "estimator": est,
                            "term": term.replace("C(lc_class, Treatment('cropland'))[T.", "lc_").replace("]", ""),
                            "coef": m.params[term], "se_hc3": m.bse[term], "ci_low": ci.loc[term, 0], "ci_high": ci.loc[term, 1],
                            "p_value": m.pvalues[term], "n": int(m.nobs), "r2": m.rsquared})
R = pd.DataFrame(out); R.to_csv(T / "climate_lc_model.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
print("point climate (60 points):"); print(X.drop_duplicates("point_id").groupby("lc_class")[["mean_VPD", "mean_P", "mean_RZSM", "elevation_m"]].median().round(3).to_string())
print("\ncorrelation of point predictors:"); print(X.drop_duplicates("point_id")[["mean_VPD", "mean_P", "mean_RZSM", "elevation_m"]].corr().round(2).to_string())
print("\n=== PRIMARY h = 2, 4"); print(R[R.primary_h].drop(columns="primary_h").round(5).to_string(index=False))
print("\n=== SUPPLEMENTARY all h, WLS, lc coefficients"); print(R[(R.estimator == "WLS") & R.term.str.startswith("lc_")][["h", "model", "term", "coef", "ci_low", "ci_high", "p_value"]].round(5).to_string(index=False))
