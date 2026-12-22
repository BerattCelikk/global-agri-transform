"""EXPLORATORY sensitivity (not pre-registered): adjust DML for FUTURE forcing between t and t+h.
In offline ERA5-Land, P, SSRD, WS and VPD at t+1..t+h are atmospheric forcing and cannot be caused
by SM; they can however share a cause (persistent circulation) with VPD_t and drive SM_{t+h}.
A: + cumulative P, mean SSRD, mean WS over t+1..t+h.  B: A + mean VPD over t+1..t+h (pulse effect).
Reuses functions from pilot_run.py (imported as text, without running its main part)."""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
root = Path(sys.argv[1]); src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])          # function definitions only
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]
rows = []
for f in sorted((root / "data" / "processed" / "pilot").glob("*_weekly_anom.parquet")):
    site = f.stem.replace("_weekly_anom", ""); w = pd.read_parquet(f).loc["1958-01-01":"2024-12-31"]
    for hh in [1, 4, 8, 12]:
        fut = pd.DataFrame(index=w.index)
        fut["Pfut"] = sum(w["P"].shift(-k) for k in range(1, hh + 1))
        for v in ["SSRD", "WS", "VPD"]:
            fut[v + "fut"] = sum(w[v].shift(-k) for k in range(1, hh + 1)) / hh
        base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        for spec, cols in {"base": [], "A_future_P_SSRD_WS": ["Pfut", "SSRDfut", "WSfut"],
                           "B_A_plus_future_VPD": ["Pfut", "SSRDfut", "WSfut", "VPDfut"]}.items():
            des = base.join(fut[cols]).dropna() if cols else base
            folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
            for ln in ["elastic_net", "linear+lightgbm"]:
                e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                rows.append({"site": site, "h_weeks": hh, "spec": spec, "learner": ln,
                             **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n", "share_treatment_var_left", "oof_r2_outcome", "oof_r2_treatment"]}})
    print(site, "done", flush=True)
S = pd.DataFrame(rows); S["status"] = "EXPLORATORY SENSITIVITY - not pre-registered"
S.to_csv(root / "results" / "tables" / "pilot_dml_sensitivity_future_forcing.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print("\n=== SENSITIVITY\n", S.drop(columns=["status"]).round(5).to_string())
