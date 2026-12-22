r"""Post hoc, EXPLORATORY (spec: logs\posthoc_2026-11-30_sensitivity_and_magnitude.md).
S1: Cinelli-Hazlett robustness values + benchmarked bounds for the batch-1 DML estimates (RZSM, B_primary, h=2,4).
S2: cumulative VPD-attributable RZSM change in each site's driest summer.
Usage: py scripts\posthoc_sensitivity_magnitude.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

root = Path(sys.argv[1]); T = root / "results" / "tables"
src = (root / "pilot_run.py").read_text(encoding="utf-8")
exec(src.split("SEED = 20261128")[0])
NLAGS = 4; PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]; FUT = ["P", "SSRD", "WS", "VPD"]; START, END = "1958-01-01", "2024-12-31"
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")
b1 = pd.read_csv(T / "batch1_dml_E1B.csv")
E = b1[(b1.spec == "B_primary") & (b1.learner == "linear+lightgbm")].set_index(["point_id", "h"])


def design(w, hh):
    base = build_design(w, "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
    fut = pd.DataFrame({f"{c}_fut{k}": w[c].shift(-k) for c in FUT for k in range(1, hh + 1)}, index=w.index)
    return base.join(fut).dropna()


def ols_t(y, X):
    """OLS with intercept; returns t-statistics (iid) and residual dof."""
    Xc = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(Xc, y, rcond=None)
    res = y - Xc @ beta; dof = len(y) - Xc.shape[1]
    s2 = res @ res / dof
    cov = s2 * np.linalg.pinv(Xc.T @ Xc)
    return beta[1:] / np.sqrt(np.diag(cov)[1:]), dof


def rv(f, fcrit=0.0):
    fq = f - fcrit
    return 0.0 if fq <= 0 else 0.5 * (np.sqrt(fq ** 4 + 4 * fq ** 2) - fq ** 2)


rows, mag = [], []
for pid in pts.index:
    w = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet").loc[START:END]
    # ---------- S1 ----------
    for hh in [2, 4]:
        des = design(w, hh); e = E.loc[(pid, hh)]
        assert int(e.n) == len(des)
        X = des.drop(columns=["Y", "D"]); cols = list(X.columns); p = X.shape[1]
        dof = len(des) - p - 1
        t = e.theta / e.se_hac; f = abs(t) / np.sqrt(dof)
        tcrit = stats.t.ppf(0.975, dof - 1)
        r2yd = t ** 2 / (t ** 2 + dof)
        rec = {"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "h": hh, "theta": e.theta, "se_hac": e.se_hac, "t_hac": t,
               "dof": dof, "partial_R2_Y_D": r2yd, "RV_q1": rv(f), "RV_q1_alpha05": rv(f, tcrit / np.sqrt(dof - 1))}
        tD, dofD = ols_t(des["D"].values, X.values)
        tY, dofY = ols_t(des["Y"].values, np.column_stack([des["D"].values, X.values]))
        tY = tY[1:]
        for bm in ["P_t0", "VPD_lag1", "SM1_lag1"]:
            j = cols.index(bm)
            r2dxj = tD[j] ** 2 / (tD[j] ** 2 + dofD); r2yxj = tY[j] ** 2 / (tY[j] ** 2 + dofY)
            rec[f"R2_D_{bm}"] = r2dxj; rec[f"R2_Y_{bm}"] = r2yxj
            for k in (1, 3):
                r2dz = k * r2dxj / (1 - r2dxj)
                if r2dz >= 1:
                    rec[f"adj_{bm}_k{k}"] = np.nan; continue
                r2zxj = k * r2dxj ** 2 / ((1 - k * r2dxj) * (1 - r2dxj))
                r2yz = min(1.0, ((np.sqrt(k) + np.sqrt(r2zxj)) / np.sqrt(1 - r2zxj)) ** 2 * (r2yxj / (1 - r2yxj)))
                bias = e.se_hac * np.sqrt(r2yz * r2dz / (1 - r2dz)) * np.sqrt(dof)
                rec[f"adj_{bm}_k{k}"] = np.sign(e.theta) * max(abs(e.theta) - bias, 0.0) if abs(e.theta) > bias else -np.sign(e.theta) * (bias - abs(e.theta))
        rows.append(rec)
    # ---------- S2 ----------
    hs = np.array([1, 2, 4, 8, 12]); th = np.array([E.loc[(pid, h)].theta for h in hs])
    thk = np.interp(np.arange(1, 13), hs, th)                          # per 0.1 kPa, k = 1..12
    jja = w[w.index.month.isin([6, 7, 8])]
    ymean = jja["VPD"].groupby(jja.index.year).mean()
    yr = int(ymean.idxmax())
    Tw = w[(w.index.year == yr) & (w.index.month == 8)].index.max()
    i = w.index.get_loc(Tw)
    vp = np.array([w["VPD"].iloc[i - k] for k in range(1, 13)])       # VPD anomaly in weeks T-1..T-12 (kPa)
    C = float(np.nansum(thk * vp / 0.1))
    sd_rz = w["RZSM"].std(); obs = float(w["RZSM"].iloc[i])
    eh2 = E.loc[(pid, 2)].theta
    mag.append({"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "dry_year": yr, "week_T": str(Tw.date()),
                "jja_mean_vpd_anom_kPa": float(ymean.max()), "C_m3m3": C, "C_mm_0_100cm": C * 1000,
                "obs_rzsm_anom_T": obs, "ratio_C_obs": C / obs if obs != 0 else np.nan, "C_in_sd_rzsm": C / sd_rz,
                "sd_rzsm_anom": sd_rz, "sd_vpd_anom": w["VPD"].std(),
                "oneweek_1sd_h2_m3m3": eh2 * w["VPD"].std() / 0.1, "oneweek_1sd_h2_mm": eh2 * w["VPD"].std() / 0.1 * 1000})
    print(pid, "done", flush=True)

S = pd.DataFrame(rows); S["status"] = "EXPLORATORY post hoc (2026-11-30)"; S.to_csv(T / "posthoc_sensitivity_CH.csv", index=False)
Mg = pd.DataFrame(mag); Mg["status"] = "EXPLORATORY post hoc (2026-11-30)"; Mg.to_csv(T / "posthoc_magnitude_dry_summer.csv", index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
q = lambda s: f"{s.median():.4g} [{s.quantile(.25):.4g}, {s.quantile(.75):.4g}]"
print("\n=== S1 Cinelli-Hazlett (B_primary, linear+lightgbm, RZSM)")
for hh in [2, 4]:
    for g, d in [("all", S[S.h == hh])] + list(S[S.h == hh].groupby("lc_class")):
        neg = d.theta < 0
        line = (f"h={hh} {g:12s} n={len(d)} partialR2_Y~D|X {q(d.partial_R2_Y_D)} | RV {q(d.RV_q1)} | RV_alpha {q(d.RV_q1_alpha05)}"
                f" | RV_alpha>0: {(d.RV_q1_alpha05 > 0).mean():.2f}")
        for bm in ["P_t0", "VPD_lag1", "SM1_lag1"]:
            for k in (1, 3):
                a = d[f"adj_{bm}_k{k}"]
                line += f" | {bm} k{k}: still<0 {((a < 0) & neg).sum()}/{int(neg.sum())}"
        print(line)
    d = S[S.h == hh]
    print(f"  benchmark partial R2 (median): " + ", ".join(f"{bm}: D {d[f'R2_D_{bm}'].median():.4f}, Y {d[f'R2_Y_{bm}'].median():.4f}" for bm in ["P_t0", "VPD_lag1", "SM1_lag1"]))
print("\n=== S2 dry-summer cumulative effect (median [IQR])")
for g, d in [("all", Mg)] + list(Mg.groupby("lc_class")):
    print(f"{g:12s} n={len(d)} JJA VPD anom {q(d.jja_mean_vpd_anom_kPa)} kPa | C {q(d.C_m3m3)} m3/m3 = {q(d.C_mm_0_100cm)} mm"
          f" | obs RZSM anom {q(d.obs_rzsm_anom_T)} | C/obs {q(d.ratio_C_obs)} | C in SD {q(d.C_in_sd_rzsm)} | 1-week 1SD h2 {q(d.oneweek_1sd_h2_mm)} mm")
print("dry years (count):", Mg.dry_year.value_counts().head(8).to_dict())
