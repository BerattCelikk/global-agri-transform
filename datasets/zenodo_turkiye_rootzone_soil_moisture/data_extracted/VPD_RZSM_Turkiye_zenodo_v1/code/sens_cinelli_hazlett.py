r"""Part A (spec: logs\prereg_2026-11-30_sensitivity_magnitude.md). EXPLORATORY.
Cinelli & Hazlett (2020) robustness values and benchmark bounds for the batch-1 E1-B estimates.
Usage: py scripts\sens_cinelli_hazlett.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1]); T = root / "results" / "tables"
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
SEED = 20261128; NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; FUT = ["P", "SSRD", "WS", "VPD"]
START, END = "1958-01-01", "2024-12-31"; Z = 1.96
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")
b1 = pd.read_csv(T / "batch1_dml_E1B.csv"); E = b1[b1.spec == "B_primary"].set_index(["point_id", "h", "learner"])
BENCH = {"P_t": "P_t0", "RZSM_lag1": "RZSM_lag1"}


def partial_r2(y, Xother, xj):
    """partial R2 of xj with y given Xother (OLS with intercept)."""
    A = np.column_stack([np.ones(len(y)), Xother])
    ry = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    rx = xj - A @ np.linalg.lstsq(A, xj, rcond=None)[0]
    return float(np.corrcoef(ry, rx)[0, 1] ** 2)


def rv(f):
    return 0.0 if f <= 0 else 0.5 * (np.sqrt(f ** 4 + 4 * f ** 2) - f ** 2)


rows, checks = [], []
for pid in pts.index:
    w = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet").loc[START:END]
    for hh in [2, 4]:
        base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in FUT for k in range(1, hh + 1)}, index=w.index)
        des = base.join(fut).dropna()
        folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
        X = des.drop(columns=["Y", "D"]); cols = list(X.columns); Y = des["Y"].values; D = des["D"].values
        bench = {}
        for name, col in BENCH.items():
            j = cols.index(col); Xo = np.delete(X.values, j, axis=1); xj = X.values[:, j]
            bench[name] = (partial_r2(D, Xo, xj), partial_r2(Y, np.column_stack([D, Xo]), xj))
        for ln in ["linear+lightgbm", "elastic_net"]:
            e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
            ref = E.loc[(pid, hh, ln)]
            match = bool(np.isclose(e["theta"], ref.theta, rtol=5e-5, atol=0)) and bool(np.isclose(e["se_hac"], ref.se_hac, rtol=5e-5))
            checks.append(match)
            th, se, n = e["theta"], e["se_hac"], len(des)
            df = n - 1; t = th / se; f = abs(t) / np.sqrt(df)
            rec = {"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "h": hh, "learner": ln, "theta": th, "se_hac": se, "t": t,
                   "df": df, "R2yd": t ** 2 / (t ** 2 + df), "RV": rv(f), "RV_alpha": rv(f - Z / np.sqrt(df - 1)),
                   "theta_matches_table": match, "significant": abs(t) >= Z}
            for name, (r2dxj, r2yxj) in bench.items():
                rec[f"R2_D_{name}"] = r2dxj; rec[f"R2_Y_{name}"] = r2yxj
                for k in (1, 2, 3):
                    r2dz = k * r2dxj / (1 - r2dxj)
                    if r2dz >= 1 or k * r2dxj >= 1:
                        rec[f"{name}_k{k}_adj"] = np.nan; rec[f"{name}_k{k}_adj_t"] = np.nan
                        rec[f"{name}_k{k}_sign_over"] = np.nan; rec[f"{name}_k{k}_sig_over"] = np.nan; continue
                    r2zxj = k * r2dxj ** 2 / ((1 - k * r2dxj) * (1 - r2dxj))
                    r2yz = min(1.0, ((np.sqrt(k) + np.sqrt(r2zxj)) / np.sqrt(1 - r2zxj)) ** 2 * (r2yxj / (1 - r2yxj)))
                    bias = se * np.sqrt(r2yz * r2dz / (1 - r2dz)) * np.sqrt(df)
                    adj = th - np.sign(th) * bias
                    adj_se = se * np.sqrt((1 - r2yz) / (1 - r2dz)) * np.sqrt(df / (df - 1))
                    adj_t = adj / adj_se
                    rec[f"{name}_k{k}_R2DZ"] = r2dz; rec[f"{name}_k{k}_R2YZ"] = r2yz
                    rec[f"{name}_k{k}_adj"] = adj; rec[f"{name}_k{k}_adj_t"] = adj_t
                    rec[f"{name}_k{k}_sign_over"] = bool(np.sign(adj) != np.sign(th))
                    rec[f"{name}_k{k}_sig_over"] = bool(abs(t) >= Z and abs(adj_t) < Z)
            rows.append(rec)
    print(pid, "done", flush=True)

S = pd.DataFrame(rows); S["status"] = "EXPLORATORY post hoc (prereg_2026-11-30_sensitivity_magnitude.md)"
S.to_csv(T / "sens_ch_sites.csv", index=False)
summ = []
for (hh, ln, cls), d in list(S.groupby(["h", "learner", "lc_class"])) + [((h, l, "all"), g) for (h, l), g in S.groupby(["h", "learner"])]:
    r = {"h": hh, "learner": ln, "class": cls, "n_sites": len(d), "n_negative": int((d.theta < 0).sum()), "n_significant": int(d.significant.sum()),
         "RV_median": d.RV.median(), "RV_min": d.RV.min(), "RV_alpha_median": d.RV_alpha.median(), "RV_alpha_min": d.RV_alpha.min(),
         "R2yd_median": d.R2yd.median()}
    for name in BENCH:
        r[f"R2_D_{name}_median"] = d[f"R2_D_{name}"].median(); r[f"R2_Y_{name}_median"] = d[f"R2_Y_{name}"].median()
        for k in (1, 2, 3):
            r[f"{name}_k{k}_sign_overturned"] = int(d[f"{name}_k{k}_sign_over"].fillna(False).astype(bool).sum())
            r[f"{name}_k{k}_sig_overturned"] = int(d[f"{name}_k{k}_sig_over"].fillna(False).astype(bool).sum())
            r[f"{name}_k{k}_undefined"] = int(d[f"{name}_k{k}_adj"].isna().sum())
    summ.append(r)
SM = pd.DataFrame(summ).sort_values(["h", "learner", "class"]); SM.to_csv(T / "sens_ch_summary.csv", index=False)
print(f"\ntheta/SE match with batch1_dml_E1B.csv: {sum(checks)}/{len(checks)}")
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 60)
print(SM.round(4).to_string(index=False))
