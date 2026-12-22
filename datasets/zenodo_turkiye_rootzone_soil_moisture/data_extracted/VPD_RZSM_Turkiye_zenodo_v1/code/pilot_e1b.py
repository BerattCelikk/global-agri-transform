"""E1 definition B (decided 2026-11-28): DML of RZSM(t+h) on VPD(t), adjusting for forcing P, SSRD, WS, VPD
at EACH week t+1..t+h (validated on synthetic data with persistent latent circulation). Primary learner
linear+lightgbm (frozen nuisance-fit rule); elastic_net reported alongside. Spec A (no future VPD) and the
original design are sensitivity analyses. PILOT DIAGNOSTICS - 6 sites."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
root = Path(sys.argv[1]); src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]
SPECS = {"B_primary": ["P", "SSRD", "WS", "VPD"], "A_no_future_VPD": ["P", "SSRD", "WS"], "original": []}
rows = []
for f in sorted((root / "data" / "processed" / "pilot").glob("*_weekly_anom.parquet")):
    site = f.stem.replace("_weekly_anom", ""); w = pd.read_parquet(f).loc["1958-01-01":"2024-12-31"]
    for hh in [1, 2, 4, 8, 12]:
        base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        for spec, fv in SPECS.items():
            fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in fv for k in range(1, hh + 1)}, index=w.index)
            des = base.join(fut).dropna() if fv else base
            folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
            for ln in ["linear+lightgbm", "elastic_net"]:
                e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                rows.append({"site": site, "h_weeks": hh, "spec": spec, "learner": ln,
                             **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n", "share_treatment_var_left", "oof_r2_outcome", "oof_r2_treatment"]}})
    print(site, "done", flush=True)
S = pd.DataFrame(rows); S["units"] = "m3/m3 per 0.1 kPa"; S["status"] = "PILOT DIAGNOSTIC - not a result"
S.to_csv(root / "results" / "tables" / "pilot_dml_E1B.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print("\n=== E1B PRIMARY (B_primary, linear+lightgbm)\n", S[(S.spec == "B_primary") & (S.learner == "linear+lightgbm")].drop(columns=["units", "status"]).round(5).to_string())
print("\n=== h = 4, all specs and learners\n", S[S.h_weeks == 4].drop(columns=["units", "status"]).round(5).to_string())
