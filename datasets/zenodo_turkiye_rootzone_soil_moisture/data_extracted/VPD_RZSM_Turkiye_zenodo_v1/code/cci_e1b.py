r"""ESA CCI SM validation of E1-B (spec: logs\protocol_deviations.md, 2026-11-28 entry).
Outcome = CCI SM weekly anomaly (flag == 0 only, 1991-2020 DOY climatology, 31-day smoothing,
weekly W-SUN mean with >= 3 valid days); comparators ERA5-Land SM1 and RZSM anomalies on the SAME
weeks. Treatment, confounders and week-by-week future forcing from ERA5-Land exactly as in
batch1_e1b.py. Period 1991-01-01..2024-12-31.

Usage: py scripts\cci_e1b.py <project_root>
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1])
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])          # function definitions only
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; HORIZONS = [1, 2, 4, 8, 12]
SPECS = {"B_primary": ["P", "SSRD", "WS", "VPD"], "A_no_future_VPD": ["P", "SSRD", "WS"], "original": []}
LEARNERS = ["linear+lightgbm", "elastic_net"]
A_START, A_END = "1991-01-01", "2024-12-31"; CLIM = ("1991-01-01", "2020-12-31"); MIN_DAYS = 3; LOW_N = 300
OUTCOMES = {"CCI": "CCI", "ERA5L_SM1": "SM1_m", "ERA5L_RZSM": "RZSM_m"}

cci_dir = root / "data" / "processed" / "cci"
cells = pd.read_csv(cci_dir / "cci_cells.csv").set_index("point_id")
tables = root / "results" / "tables"; tables.mkdir(parents=True, exist_ok=True)
SEASON = {12: "DJF", 1: "DJF", 2: "DJF", 3: "MAM", 4: "MAM", 5: "MAM", 6: "JJA", 7: "JJA", 8: "JJA",
          9: "SON", 10: "SON", 11: "SON"}


def weekly_path(pid):
    p = root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet"
    return p if p.exists() else root / "data" / "processed" / "pilot" / f"{pid}_weekly_anom.parquet"


# optional: run a subset of points and write outputs with a filename tag (analysis settings unchanged)
ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
TAG = sys.argv[3] if len(sys.argv) > 3 else ""
cov_rows, rows, skipped = [], [], {}
for pid in (ONLY if ONLY else cells.index):
    fd = cci_dir / f"{pid}_cci_daily.parquet"
    if not fd.exists():
        skipped[pid] = "no CCI daily file"; continue
    d = pd.read_parquet(fd)
    d["date"] = pd.to_datetime(d["date"]); d = d.set_index("date").sort_index()
    valid = (d["flag"] == 0) & np.isfinite(d["sm"])
    s = d["sm"].where(valid)
    # coverage
    cov = {"point_id": pid, "lc_class": cells.at[pid, "lc_class"], "stratum": cells.at[pid, "stratum"],
           "cell_lat": cells.at[pid, "cell_lat"], "cell_lon": cells.at[pid, "cell_lon"],
           "dist_km": round(float(cells.at[pid, "dist_km"]), 2),
           "first_day": str(d.index.min().date()), "last_day": str(d.index.max().date()),
           "n_days": int(len(d)), "share_valid_all": float(valid.mean())}
    dec = (d.index.year // 10) * 10
    for k, v in valid.groupby(dec).mean().items():
        cov[f"valid_{k}s"] = float(v)
    for k, v in valid.groupby(d.index.month.map(SEASON)).mean().items():
        cov[f"valid_{k}"] = float(v)
    a91 = valid.loc[A_START:A_END]
    for k, v in a91.groupby(a91.index.month.map(SEASON)).mean().items():
        cov[f"valid_{k}_1991_2024"] = float(v)
    # anomalies (daily) and weekly mean of valid anomalies
    sf = s.to_frame("CCI")
    mu, sd = doy_climatology(sf, CLIM[0], CLIM[1], 31)
    an = anomalies(sf, mu)["CCI"]
    wk = an.resample("W-SUN")
    cci_w = wk.mean().where(wk.count() >= MIN_DAYS)
    cci_w.index.name = "week_end"
    w = pd.read_parquet(weekly_path(pid))
    w = w.join(cci_w.rename("CCI"), how="left").loc[A_START:A_END]
    w["SM1_m"] = w["SM1"].where(w["CCI"].notna())
    w["RZSM_m"] = w["RZSM"].where(w["CCI"].notna())
    n_weeks = int(w["CCI"].notna().sum())
    low_n = n_weeks < LOW_N
    cov.update({"valid_weeks_1991_2024": n_weeks, "weeks_1991_2024": int(len(w)), "low_n": low_n})
    cov_rows.append(cov)
    for hh in HORIZONS:
        for src_name, col in OUTCOMES.items():
            base = build_design(w, "VPD", col, hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
            for spec, fv in SPECS.items():
                fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in fv for k in range(1, hh + 1)}, index=w.index)
                des = base.join(fut).dropna() if fv else base
                if len(des) < 50:
                    skipped[f"{pid}|{src_name}|{spec}|h{hh}"] = f"only {len(des)} rows"; continue
                folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
                sd_vpd, sd_out = float(des["D"].std()), float(des["Y"].std())
                for ln in LEARNERS:
                    e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
                    rows.append({"point_id": pid, "lc_class": cells.at[pid, "lc_class"], "stratum": cells.at[pid, "stratum"],
                                 "outcome_source": src_name, "spec": spec, "learner": ln, "h": hh,
                                 **{k: e[k] for k in ["theta", "se_hac", "ci_low", "ci_high", "p_value", "n",
                                                      "oof_r2_outcome", "oof_r2_treatment"]},
                                 "low_n": low_n, "sd_vpd": sd_vpd, "sd_outcome": sd_out,
                                 "std_effect": e["theta"] * (sd_vpd / 0.1) / sd_out})
    print(pid, "done", n_weeks, "valid weeks", flush=True)

C = pd.DataFrame(cov_rows); C.to_csv(tables / f"cci_coverage{TAG}.csv", index=False)
S = pd.DataFrame(rows); S.to_csv(tables / f"cci_dml_E1B{TAG}.csv", index=False)
(tables / f"cci_dml_E1B_skipped{TAG}.json").write_text(json.dumps(skipped, indent=1))
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
print(f"\npoints with CCI: {len(C)}, low_n: {int(C.low_n.sum())}, skipped entries: {len(skipped)}")
for k, v in list(skipped.items())[:30]:
    print("  skipped", k, v)
print("\n=== COVERAGE (median over points, by class)")
cols = [c for c in C.columns if c.startswith("valid_") and c != "valid_weeks_1991_2024"] + ["valid_weeks_1991_2024"]
print(C.groupby("lc_class")[cols].median().round(3).T.to_string())
if len(S):
    prim = S[(S.spec == "B_primary") & (S.learner == "linear+lightgbm")]
    print("\n=== B_primary, linear+lightgbm: by outcome, class, h (unweighted summary of point estimates)")
    print(prim.groupby(["outcome_source", "lc_class", "h"]).agg(
        n_points=("theta", "size"), median_n=("n", "median"), median_theta=("theta", "median"),
        median_std_effect=("std_effect", "median"), share_negative=("theta", lambda x: float((x < 0).mean())),
        share_p_lt_005=("p_value", lambda x: float((x < 0.05).mean()))).round(5).to_string())
