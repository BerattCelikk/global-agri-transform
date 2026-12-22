r"""(A) CCI sample check, spec logs\prereg_2026-11-29_climate_lc_and_cci_sample.md.
ERA5-Land SM1 and RZSM, E1-B as in cci_e1b.py, on ALL weeks 1991-2024, compared with the same outcomes
on CCI-valid weeks (results\tables\cci_dml_E1B.csv).

Usage: py scripts\cci_sample_check.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1])
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; HORIZONS = [1, 2, 4, 8, 12]
SPECS = {"B_primary": ["P", "SSRD", "WS", "VPD"], "A_no_future_VPD": ["P", "SSRD", "WS"], "original": []}
LEARNERS = ["linear+lightgbm", "elastic_net"]
A_START, A_END = "1991-01-01", "2024-12-31"
OUT = {"ERA5L_SM1": "SM1", "ERA5L_RZSM": "RZSM"}
T = root / "results" / "tables"
CC = pd.read_csv(T / "cci_dml_E1B.csv")
CC = CC[CC.outcome_source.isin(OUT)]
pts = CC[["point_id", "lc_class", "stratum", "deviation_point"]].drop_duplicates().set_index("point_id")


def weekly_path(pid):
    p = root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet"
    return p if p.exists() else root / "data" / "processed" / "pilot" / f"{pid}_weekly_anom.parquet"


rows = []
for pid in pts.index:
    w = pd.read_parquet(weekly_path(pid)).loc[A_START:A_END]
    for hh in HORIZONS:
        for src_name, col in OUT.items():
            base = build_design(w, "VPD", col, hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
            for spec, fv in SPECS.items():
                fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in fv for k in range(1, hh + 1)}, index=w.index)
                des = base.join(fut).dropna() if fv else base
                folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
                sd_vpd, sd_out = float(des["D"].std()), float(des["Y"].std())
                for ln in LEARNERS:
                    e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                    rows.append({"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "stratum": pts.at[pid, "stratum"],
                                 "deviation_point": bool(pts.at[pid, "deviation_point"]), "outcome_source": src_name,
                                 "sample": "all_weeks", "spec": spec, "learner": ln, "h": hh,
                                 **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n",
                                                      "oof_r2_outcome", "oof_r2_treatment"]},
                                 "sd_vpd": sd_vpd, "sd_outcome": sd_out, "std_effect": e["theta"] * (sd_vpd / 0.1) / sd_out})
    print(pid, "done", flush=True)

A = pd.DataFrame(rows)
B = CC.assign(sample="cci_weeks")[A.columns]
S = pd.concat([A, B], ignore_index=True)
S.to_csv(T / "cci_sample_check.csv", index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
q25 = lambda x: x.quantile(0.25); q75 = lambda x: x.quantile(0.75)
for label, sel in [("64 POINTS", S), ("61 PRE-REGISTERED", S[~S.deviation_point])]:
    P = sel[(sel.spec == "B_primary") & (sel.learner == "linear+lightgbm")]
    print(f"\n######## {label}")
    print(P.groupby(["outcome_source", "lc_class", "h", "sample"]).agg(
        n_points=("theta", "size"), median_n=("n", "median"), median_theta=("theta", "median"),
        median_std_effect=("std_effect", "median"), share_negative=("theta", lambda x: float((x < 0).mean()))).round(5).to_string())
    W = P.pivot_table(index=["point_id", "lc_class", "outcome_source", "h"], columns="sample", values=["theta", "std_effect"])
    D = pd.DataFrame({"d_theta": W[("theta", "all_weeks")] - W[("theta", "cci_weeks")],
                      "d_std": W[("std_effect", "all_weeks")] - W[("std_effect", "cci_weeks")]}).reset_index()
    print("\npaired difference all_weeks minus cci_weeks (median [IQR])")
    print(D.groupby(["outcome_source", "lc_class", "h"]).agg(
        n=("d_theta", "size"), d_theta_med=("d_theta", "median"), d_theta_q25=("d_theta", q25), d_theta_q75=("d_theta", q75),
        d_std_med=("d_std", "median"), d_std_q25=("d_std", q25), d_std_q75=("d_std", q75)).round(5).to_string())
