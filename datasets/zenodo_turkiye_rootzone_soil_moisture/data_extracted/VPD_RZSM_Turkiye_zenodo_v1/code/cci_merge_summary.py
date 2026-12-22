r"""Merge the 61-point pre-registered CCI results with the 5-point deviation results (cell_rule column),
and print the summaries for all 66 points and for the 61 pre-registered points.

Inputs : results\tables\cci_dml_E1B.csv / cci_coverage.csv (first run, 61 estimated points)
         results\tables\cci_dml_E1B_coastal5.csv / cci_coverage_coastal5.csv (deviation run)
Outputs: the first-run files are kept as *_prereg_run.csv; cci_dml_E1B.csv and cci_coverage.csv
         become the merged 66-point tables with cell_rule.

Usage: py scripts\cci_merge_summary.py <project_root>
"""
import sys
from pathlib import Path
import pandas as pd

T = Path(sys.argv[1]) / "results" / "tables"
COAST = ["CROP_38.6_27.0", "FORE_36.2_29.7", "FORE_40.8_40.2", "FORE_36.3_35.9", "GRAS_39.3_26.3"]
for name in ["cci_dml_E1B", "cci_coverage"]:
    keep = T / f"{name}_prereg_run.csv"
    if not keep.exists():
        (T / f"{name}.csv").rename(keep)
S0 = pd.read_csv(T / "cci_dml_E1B_prereg_run.csv"); S0 = S0[~S0.point_id.isin(COAST)]
C0 = pd.read_csv(T / "cci_coverage_prereg_run.csv"); C0 = C0[~C0.point_id.isin(COAST)]
S1 = pd.read_csv(T / "cci_dml_E1B_coastal5.csv"); C1 = pd.read_csv(T / "cci_coverage_coastal5.csv")
rule = pd.read_csv(Path(sys.argv[1]) / "data" / "processed" / "cci" / "cci_cells.csv").set_index("point_id")["cell_rule"]
S = pd.concat([S0, S1], ignore_index=True); C = pd.concat([C0, C1], ignore_index=True)
S["cell_rule"] = S.point_id.map(rule); C["cell_rule"] = C.point_id.map(rule)
S["deviation_point"] = S.point_id.isin(COAST); C["deviation_point"] = C.point_id.isin(COAST)
S.to_csv(T / "cci_dml_E1B.csv", index=False); C.to_csv(T / "cci_coverage.csv", index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
print("=== 5 deviation points: coverage")
print(C1[["point_id", "cell_lat", "cell_lon", "dist_km", "share_valid_all", "valid_weeks_1991_2024", "low_n"]].to_string())
for label, sel in [("ALL 66", S), ("61 PRE-REGISTERED", S[~S.deviation_point])]:
    cc = C if label == "ALL 66" else C[~C.deviation_point]
    print(f"\n######## {label}: points with estimates = {sel.point_id.nunique()}, low_n = {int(cc.low_n.sum())}")
    cc = cc.assign(wshare=cc.valid_weeks_1991_2024 / cc.weeks_1991_2024)
    print(cc.groupby("lc_class").agg(n_points=("point_id", "size"), valid_weeks_median=("valid_weeks_1991_2024", "median"),
                                     week_share_median=("wshare", "median")).round(3).to_string())
    prim = sel[(sel.spec == "B_primary") & (sel.learner == "linear+lightgbm")]
    print(prim.groupby(["outcome_source", "lc_class", "h"]).agg(
        n_points=("theta", "size"), median_theta=("theta", "median"), median_std_effect=("std_effect", "median"),
        share_negative=("theta", lambda x: float((x < 0).mean())),
        share_p_lt_005=("p_value", lambda x: float((x < 0.05).mean()))).round(5).to_string())
    p = prim[prim.h == 2].pivot(index="point_id", columns="outcome_source", values="theta")
    q = prim[prim.h == 2].pivot(index="point_id", columns="outcome_source", values="std_effect")
    print(f"Spearman h=2 theta CCI vs ERA5L_SM1: {p.CCI.corr(p.ERA5L_SM1, method='spearman'):.3f} (n={p.dropna().shape[0]}); "
          f"std_effect: {q.CCI.corr(q.ERA5L_SM1, method='spearman'):.3f}; theta CCI vs ERA5L_RZSM: {p.CCI.corr(p.ERA5L_RZSM, method='spearman'):.3f}")
