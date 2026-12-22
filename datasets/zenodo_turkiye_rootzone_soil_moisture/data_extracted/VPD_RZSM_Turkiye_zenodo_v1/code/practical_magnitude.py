r"""Part B (spec: logs\prereg_2026-11-30_sensitivity_magnitude.md). ILLUSTRATIVE / EXPLORATORY.
B1 unit conversion, B2 sustained A90 summer anomaly, B3 observed driest summer.
Usage: py scripts\practical_magnitude.py <project_root>
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

root = Path(sys.argv[1]); T = root / "results" / "tables"
pts = pd.read_csv(root / "data" / "points_batch1.csv").set_index("point_id")
b1 = pd.read_csv(T / "batch1_dml_E1B.csv")
E = b1[(b1.spec == "B_primary") & (b1.learner == "linear+lightgbm")].set_index(["point_id", "h"])
HS = np.array([1, 2, 4, 8, 12])


def theta_k(pid, k):
    """pulse response at lag k weeks (per 0.1 kPa), linear interpolation between estimated horizons, 0 beyond 12."""
    th = np.array([E.loc[(pid, h)].theta for h in HS])
    k = np.asarray(k, float)
    return np.where((k >= 1) & (k <= 12), np.interp(k, HS, th), 0.0)


rows = []
for pid in pts.index:
    w = pd.read_parquet(root / "data" / "processed" / "batch1" / f"{pid}_weekly_anom.parquet").loc["1958-01-01":"2024-12-31"]
    sd_vpd, sd_rz = w["VPD"].std(), w["RZSM"].std()
    jja = w[w.index.month.isin([6, 7, 8])]
    jmean = jja["VPD"].groupby(jja.index.year).mean()
    endaug = w[w.index.month == 8].groupby(w[w.index.month == 8].index.year).apply(lambda g: g.index.max())
    rz_endaug = pd.Series({y: w.at[t, "RZSM"] for y, t in endaug.items()})
    r = {"point_id": pid, "lc_class": pts.at[pid, "lc_class"], "sd_vpd_anom": sd_vpd, "sd_rzsm_anom": sd_rz,
         "sd_rzsm_endaug_interannual": rz_endaug.std()}
    # B1
    for h in (2, 4):
        th = E.loc[(pid, h)].theta
        r[f"B1_h{h}_mm_per_0p1kPa"] = th * 1000
        r[f"B1_h{h}_mm_per_1sdVPD"] = th * sd_vpd / 0.1 * 1000
        r[f"B1_h{h}_frac_sd_rzsm_per_1sdVPD"] = th * sd_vpd / 0.1 / sd_rz
    # B2
    A90 = float(jmean.quantile(0.9))
    C2 = float(np.sum(theta_k(pid, np.arange(1, 14)) * A90 / 0.1))
    r.update({"B2_A90_kPa": A90, "B2_C_m3m3": C2, "B2_C_mm": C2 * 1000, "B2_C_frac_sd_endaug": C2 / rz_endaug.std()})
    # B3
    yr = int(jmean.idxmax()); Tw = endaug[yr]; iT = w.index.get_loc(Tw)
    wk = jja[jja.index.year == yr]
    lags = np.array([iT - w.index.get_loc(t) for t in wk.index])
    keep = (lags >= 1)
    C3 = float(np.nansum(theta_k(pid, lags[keep]) * wk["VPD"].values[keep] / 0.1))
    obs = float(w.at[Tw, "RZSM"])
    r.update({"B3_dry_year": yr, "B3_jja_mean_vpd_anom_kPa": float(jmean.max()), "B3_end_week": str(Tw.date()),
              "B3_C_m3m3": C3, "B3_C_mm": C3 * 1000, "B3_obs_endaug_rzsm_anom_m3m3": obs, "B3_obs_mm": obs * 1000,
              "B3_ratio_C_obs": C3 / obs if obs != 0 else np.nan, "B3_n_weeks_used": int(keep.sum()), "B3_n_weeks_lag_gt12": int((lags > 12).sum())})
    rows.append(r)

S = pd.DataFrame(rows); S["status"] = "ILLUSTRATIVE / EXPLORATORY post hoc (prereg_2026-11-30_sensitivity_magnitude.md)"
S.to_csv(T / "practical_magnitude_sites.csv", index=False)
num = [c for c in S.columns if c.startswith(("B1_", "B2_", "B3_")) and c not in ("B3_dry_year", "B3_end_week")]
out = []
for g, d in [("all", S)] + list(S.groupby("lc_class")):
    for c in num:
        out.append({"class": g, "quantity": c, "n": int(d[c].notna().sum()), "median": d[c].median(), "q25": d[c].quantile(.25), "q75": d[c].quantile(.75),
                    "min": d[c].min(), "max": d[c].max()})
SU = pd.DataFrame(out); SU.to_csv(T / "practical_magnitude_summary.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 400)
print(SU.pivot_table(index="quantity", columns="class", values="median").round(4).to_string())
print("\nIQR (all):"); print(SU[SU["class"] == "all"][["quantity", "q25", "median", "q75"]].round(4).to_string(index=False))
print("\nmost common driest year:", S.B3_dry_year.value_counts().head(6).to_dict())
