import pandas as pd, numpy as np, os
root = os.path.expandvars(r"%USERPROFILE%\Documents\VPD_SM_Causal_Turkiye")
S = pd.read_csv(os.path.join(root, "results", "tables", "batch1_dml_E1B.csv"))
S = S[(S.spec == "B_primary") & (S.learner == "linear+lightgbm")]
sd = {}
for pid in S.point_id.unique():
    w = pd.read_parquet(os.path.join(root, "data", "processed", "batch1", f"{pid}_weekly_anom.parquet")).loc["1958":"2024"]
    sd[pid] = (w["VPD"].std(), w["RZSM"].std(), w["RZSM_abs"].mean(), w["VPD_abs"].mean(), w["P_abs"].mean())
X = S.join(pd.DataFrame(sd, index=["sdVPD", "sdRZSM", "mRZSM", "mVPD", "mP"]).T, on="point_id")
X["std_eff"] = X.theta * (X.sdVPD / 0.1) / X.sdRZSM       # RZSM SD change per 1 SD VPD
X["pct_of_mean_per_sdVPD"] = 100 * X.theta * (X.sdVPD / 0.1) / X.mRZSM
print(X.groupby(["lc_class", "h"])[["sdVPD", "sdRZSM", "mRZSM", "std_eff", "pct_of_mean_per_sdVPD"]].median().round(4).to_string())
h4 = X[X.h == 4]
print("\nclass medians of climate (h=4 rows):")
print(h4.groupby("lc_class")[["mVPD", "mP", "mRZSM"]].median().round(3).to_string())
print("\nSpearman corr at h=4, theta vs mean P, mean VPD, mean RZSM:")
for c in ["mP", "mVPD", "mRZSM"]:
    print(c, round(h4[["theta", c]].corr("spearman").iloc[0, 1], 3))
