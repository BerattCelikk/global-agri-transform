"""Batch 1 E1-B: same preprocessing as pilot_run.py (hourly -> daily -> DOY anomalies vs 1981-2010
-> weekly) and the same DML design as pilot_e1b.py (week-by-week future P, SSRD, WS, VPD; specs
B_primary, A_no_future_VPD, original; learners linear+lightgbm and elastic_net; h = 1,2,4,8,12;
same folds, purge, HAC lag and 0.1 kPa scale). Function definitions are taken from pilot_run.py.
Runs on every point that has an hourly parquet. PILOT-STAGE DIAGNOSTICS.

Usage: py scripts\batch1_e1b.py <project_root>
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1])
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])          # function definitions only
SEED = 20261128; START, END = "1958-01-01", "2024-12-31"; REF = ("1981-01-01", "2010-12-31")
NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; HORIZONS = [1, 2, 4, 8, 12]
SPECS = {"B_primary": ["P", "SSRD", "WS", "VPD"], "A_no_future_VPD": ["P", "SSRD", "WS"], "original": []}
LEARNERS = ["linear+lightgbm", "elastic_net"]

proc = root / "data" / "processed" / "batch1"
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")
out_tables = root / "results" / "tables"; out_tables.mkdir(parents=True, exist_ok=True)
rows, skipped = [], {}
for pid in pts.index:
    f = proc / f"{pid}_hourly.parquet"
    if not f.exists():
        skipped[pid] = "no hourly parquet"; continue
    h = pd.read_parquet(f)
    h.index = pd.to_datetime(h["time"], utc=True); h = h.drop(columns=["time"]).sort_index().astype("float64")
    acc = {v: audit_accumulation(h[v].loc["2000-01-01":"2000-12-31"])["status"] for v in ["tp", "ssrd"] if v in h}
    if acc.get("tp") == "looks_accumulated" or acc.get("ssrd") == "looks_accumulated":
        skipped[pid] = f"flux looks accumulated {acc}"; print(pid, skipped[pid], flush=True); continue
    d = hourly_to_daily(h).loc[START:END]; d.to_parquet(proc / f"{pid}_daily.parquet")
    phys = d.drop(columns=["n_hours", "VPD_neg_hours"])
    mu, sd = doy_climatology(phys, REF[0], REF[1], 31)
    w = daily_to_weekly(anomalies(phys, mu)).join(daily_to_weekly(phys).add_suffix("_abs"))
    w.to_parquet(proc / f"{pid}_weekly_anom.parquet")
    w = w.loc[START:END]
    for hh in HORIZONS:
        base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        for spec, fv in SPECS.items():
            fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in fv for k in range(1, hh + 1)}, index=w.index)
            des = base.join(fut).dropna() if fv else base
            folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
            for ln in LEARNERS:
                e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                rows.append({"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "stratum": pts.at[pid, "stratum"],
                             "spec": spec, "learner": ln, "h": hh,
                             **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n",
                                                  "oof_r2_outcome", "oof_r2_treatment"]}})
    print(pid, "done", flush=True)

S = pd.DataFrame(rows)
S.to_csv(out_tables / "batch1_dml_E1B.csv", index=False)
(out_tables / "batch1_dml_E1B_skipped.json").write_text(json.dumps(skipped, indent=1))
print(f"\npoints analysed: {S.point_id.nunique() if len(S) else 0}, skipped: {len(skipped)}")
for k, v in skipped.items():
    print("  skipped", k, v)
if len(S):
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 500)
    prim = S[(S.spec == "B_primary") & (S.learner == "linear+lightgbm")]
    print("\n=== B_primary, linear+lightgbm: per class and h (unweighted summary of point estimates)")
    print(prim.groupby(["lc_class", "h"]).agg(n_points=("theta", "size"), median_theta=("theta", "median"),
                                              share_negative=("theta", lambda x: float((x < 0).mean())),
                                              share_p_lt_005=("p_value", lambda x: float((x < 0.05).mean()))).round(5).to_string())
