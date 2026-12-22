"""VPD -> soil moisture pilot (ERA5-Land, 6 Türkiye sites). Same methods as notebook 01 sections 3-7
(project src/vpd.py, src/era5_io.py, src/causal.py, config.yaml 2026-11-28). Outputs are PILOT DIAGNOSTICS."""
import json, sys, datetime, platform, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from sklearn.base import clone, BaseEstimator, RegressorMixin
warnings.filterwarnings("ignore")


def es_kpa(t_c):
    t_c = np.asarray(t_c, dtype="float64")
    return 0.6108 * np.exp(17.27 * t_c / (t_c + 237.3))

def vpd_kpa(t_c, td_c):
    return es_kpa(t_c) - es_kpa(td_c)

def vpd_qc(vpd, tolerance=-0.05):
    v = np.asarray(vpd, dtype="float64")
    finite = np.isfinite(v)
    return {
        "n": int(v.size),
        "n_nan": int((~finite).sum()),
        "n_negative": int((v[finite] < 0).sum()),
        "n_below_tolerance": int((v[finite] < tolerance).sum()),
        "min": float(np.nanmin(v)) if finite.any() else np.nan,
        "max": float(np.nanmax(v)) if finite.any() else np.nan,
    }

def kelvin_to_celsius(x):
    return np.asarray(x, dtype="float64") - 273.15

def audit_accumulation(s):
    s = s.dropna()
    if s.empty:
        return {"status": "empty"}
    d = s.diff()
    h = s.index.hour
    within = (h >= 2) & (h <= 23)
    nondecr = float((d[within] >= -1e-12).mean())
    status = "looks_accumulated" if nondecr > 0.98 and s.max() > 5 * s.quantile(0.5) else "looks_hourly"
    return {"share_nondecreasing_within_day": nondecr, "status": status}

def hourly_to_daily(df, local_offset_hours=2, min_hours=20):
    d = df.copy()
    d.index = d.index + pd.Timedelta(hours=local_offset_hours)   # fixed offset 'local' day
    t = kelvin_to_celsius(d["t2m"]); td = kelvin_to_celsius(d["d2m"])
    d["T"] = t; d["Td"] = td
    d["VPD"] = vpd_kpa(t, td)
    if {"u10", "v10"} <= set(d.columns):
        d["WS"] = np.sqrt(d["u10"] ** 2 + d["v10"] ** 2)
    day = d.index.floor("D")
    g = d.groupby(day)
    out = pd.DataFrame(index=g.size().index)
    out["n_hours"] = g.size()
    out["T"] = g["T"].mean(); out["Td"] = g["Td"].mean()
    out["Tmax"] = g["T"].max()
    out["VPD"] = g["VPD"].mean(); out["VPDmax"] = g["VPD"].max()
    out["VPD_neg_hours"] = g["VPD"].apply(lambda x: int((x < 0).sum()))
    if "ssrd" in d:
        day_mask = d["ssrd"] > 0
        out["VPDday"] = d["VPD"].where(day_mask).groupby(day).mean()
        out["SSRD"] = g["ssrd"].sum() / 1e6                 # MJ m-2 day-1
    if "tp" in d:
        out["P"] = g["tp"].sum() * 1000.0                  # mm day-1
    if "WS" in d:
        out["WS"] = g["WS"].mean()
    for k in (1, 2, 3, 4):
        c = f"swvl{k}"
        if c in d:
            out[f"SM{k}"] = g[c].mean()
    if "sf" in d:
        out["SNOWFALL"] = g["sf"].sum() * 1000.0           # mm w.e. day-1
    if "sde" in d:
        out["SNOWDEPTH"] = g["sde"].mean()
    if {"SM1", "SM2", "SM3"} <= set(out.columns):
        out["RZSM"] = (7 * out["SM1"] + 21 * out["SM2"] + 72 * out["SM3"]) / 100.0
    bad = out["n_hours"] < min_hours
    out.loc[bad, out.columns.difference(["n_hours"])] = np.nan
    out.index = pd.DatetimeIndex(out.index.tz_localize(None), name="date")
    return out

def daily_to_weekly(daily, min_days=6):
    num = daily.select_dtypes("number")
    w = num.resample("W-SUN")
    out = w.mean()
    n = w.count().max(axis=1)
    out[n < min_days] = np.nan
    out.index.name = "week_end"
    return out

def doy_climatology(daily, ref_start, ref_end, smooth_days=31):
    ref = daily.loc[ref_start:ref_end].select_dtypes("number")
    doy = _doy365(ref.index)
    mu = ref.groupby(doy).mean(); sd = ref.groupby(doy).std()
    mu = _circ_smooth(mu, smooth_days); sd = _circ_smooth(sd, smooth_days)
    return mu, sd

def _doy365(idx):
    doy = idx.dayofyear.values.copy()
    leap = idx.is_leap_year
    doy[(leap) & (doy > 59)] -= 1
    return doy

def _circ_smooth(frame, win):
    frame = frame.reindex(range(1, 366))
    pad = win // 2
    ext = pd.concat([frame.iloc[-pad:], frame, frame.iloc[:pad]])
    sm = ext.rolling(win, center=True, min_periods=1).mean()
    return sm.iloc[pad:pad + 365].set_axis(frame.index)

def anomalies(daily, mu, sd=None, standardise=False):
    doy = _doy365(daily.index)
    cols = [c for c in daily.columns if c in mu.columns]
    a = daily[cols] - mu.loc[doy, cols].values
    if standardise:
        a = a / sd.loc[doy, cols].values
    return a

def build_design(weekly, treatment, outcome, h, confounders_now, lag_vars, n_lags,
                 add_season=True, add_trend=True, freq="week"):
    df = pd.DataFrame(index=weekly.index)
    df["Y"] = weekly[outcome].shift(-h)
    df["D"] = weekly[treatment]
    for c in confounders_now:
        df[f"{c}_t0"] = weekly[c]
    for c in lag_vars:
        for k in range(1, n_lags + 1):
            df[f"{c}_lag{k}"] = weekly[c].shift(k)
    if add_season:
        if freq == "month":
            m = df.index.month.astype(float).values
            df["sin_season"] = np.sin(2 * np.pi * m / 12.0)
            df["cos_season"] = np.cos(2 * np.pi * m / 12.0)
        else:
            w = df.index.isocalendar().week.astype(float).values
            df["sin_season"] = np.sin(2 * np.pi * w / 52.18)
            df["cos_season"] = np.cos(2 * np.pi * w / 52.18)
    if add_trend:
        df["year"] = df.index.year + df.index.dayofyear / 366.0
    return df.dropna()

def blocked_purged_folds(n, n_blocks, purge):
    edges = np.linspace(0, n, n_blocks + 1).astype(int)
    folds = []
    for b in range(n_blocks):
        lo, hi = edges[b], edges[b + 1]
        test = np.arange(lo, hi)
        train_mask = np.ones(n, bool)
        train_mask[max(0, lo - purge):min(n, hi + purge)] = False
        folds.append((np.where(train_mask)[0], test))
    return folds

def newey_west_var(psi, lag):
    psi = np.asarray(psi, float) - np.mean(psi)
    n = psi.size
    v = np.dot(psi, psi) / n
    for k in range(1, lag + 1):
        w = 1.0 - k / (lag + 1.0)
        v += 2.0 * w * np.dot(psi[k:], psi[:-k]) / n
    return v

def effective_n(x):
    x = np.asarray(x, float); x = x - x.mean()
    r1 = np.corrcoef(x[1:], x[:-1])[0, 1]
    return float(len(x) * (1 - r1) / (1 + r1)), float(r1)

def dml_plr(design, learner_y, learner_d, folds, hac_lag, scale=1.0, alpha=0.05):
    X = design.drop(columns=["Y", "D"]).values
    Y = design["Y"].values; D = design["D"].values
    yhat = np.full_like(Y, np.nan, float); dhat = np.full_like(D, np.nan, float)
    r2y, r2d = [], []
    for tr, te in folds:
        my = clone(learner_y).fit(X[tr], Y[tr]); md = clone(learner_d).fit(X[tr], D[tr])
        yhat[te] = my.predict(X[te]); dhat[te] = md.predict(X[te])
        r2y.append(1 - np.var(Y[te] - yhat[te]) / np.var(Y[te]))
        r2d.append(1 - np.var(D[te] - dhat[te]) / np.var(D[te]))
    u = Y - yhat; v = D - dhat
    theta = np.sum(v * u) / np.sum(v * v)
    psi = (u - theta * v) * v                    # orthogonal score
    J = np.mean(v * v)
    var_hac = newey_west_var(psi, hac_lag) / (J ** 2) / len(Y)
    var_iid = np.mean(psi ** 2) / (J ** 2) / len(Y)
    se = np.sqrt(var_hac)
    z = stats.norm.ppf(1 - alpha / 2)
    neff, r1 = effective_n(psi)
    return {
        "theta": theta * scale, "se_hac": se * scale, "se_iid": np.sqrt(var_iid) * scale,
        "ci_low": (theta - z * se) * scale, "ci_high": (theta + z * se) * scale,
        "p_value": 2 * (1 - stats.norm.cdf(abs(theta / se))),
        "n": int(len(Y)), "n_eff_score": neff, "score_lag1_autocorr": r1,
        "resid_treatment_var": float(np.var(v)), "treatment_var": float(np.var(D)),
        "share_treatment_var_left": float(np.var(v) / np.var(D)),
        "oof_r2_outcome": float(np.mean(r2y)), "oof_r2_treatment": float(np.mean(r2d)),
        "scale": scale, "u": u, "v": v,
    }

def difference_ci(est_a, est_b, alpha=0.05):
    d = est_a["theta"] - est_b["theta"]
    se = np.sqrt(est_a["se_hac"] ** 2 + est_b["se_hac"] ** 2)
    z = stats.norm.ppf(1 - alpha / 2)
    return {"diff": d, "se": se, "ci_low": d - z * se, "ci_high": d + z * se,
            "p_value": 2 * (1 - stats.norm.cdf(abs(d / se)))}

class LinearThenBoost(BaseEstimator, RegressorMixin):

    def __init__(self, booster=None):
        self.booster = booster

    def fit(self, X, y):
        from sklearn.linear_model import Ridge
        self.lin_ = Ridge(alpha=1e-6).fit(X, y)
        r = y - self.lin_.predict(X)
        self.boost_ = clone(self.booster).fit(X, r)
        return self

    def predict(self, X):
        return self.lin_.predict(X) + self.boost_.predict(X)

def make_learner(name, seed=0):
    if name.startswith("linear+"):
        return LinearThenBoost(make_learner(name.split("+", 1)[1], seed))
    if name == "lightgbm":
        from lightgbm import LGBMRegressor
        return LGBMRegressor(n_estimators=300, learning_rate=0.05, num_leaves=15,
                             min_child_samples=40, subsample=0.8, subsample_freq=1,
                             colsample_bytree=0.8, random_state=seed, verbose=-1)
    if name == "elastic_net":
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import ElasticNetCV
        return make_pipeline(StandardScaler(), ElasticNetCV(l1_ratio=[.1, .5, .9, 1.0],
                                                            cv=5, random_state=seed))
    raise ValueError(name)

def run_pcmciplus(frame, var_names, tau_max, pc_alpha, alpha_level=0.05, fdr="fdr_bh",
                  verbosity=0):
    from tigramite import data_processing as pp
    from tigramite.pcmci import PCMCI
    from tigramite.independence_tests.parcorr import ParCorr
    data = frame[var_names].values
    mask = ~np.isfinite(data)
    dataframe = pp.DataFrame(np.nan_to_num(data), var_names=var_names, mask=mask)
    pcmci = PCMCI(dataframe=dataframe, cond_ind_test=ParCorr(significance="analytic",
                                                            mask_type="y"),
                  verbosity=verbosity)
    res = pcmci.run_pcmciplus(tau_min=0, tau_max=tau_max, pc_alpha=pc_alpha,
                              fdr_method=fdr if fdr else "none")
    rows = []
    g = res["graph"]; val = res["val_matrix"]; p = res["p_matrix"]
    for i in range(len(var_names)):
        for j in range(len(var_names)):
            for tau in range(tau_max + 1):
                if g[i, j, tau] != "":
                    if tau == 0 and i > j:     # contemporaneous links appear twice
                        continue
                    rows.append({"source": var_names[i], "target": var_names[j],
                                 "lag": tau, "edge": g[i, j, tau],
                                 "mci": float(val[i, j, tau]), "p": float(p[i, j, tau])})
    return res, pd.DataFrame(rows)

SEED = 20261128; START, END = "1958-01-01", "2024-12-31"; REF = ("1981-01-01", "2010-12-31")
HORIZONS = [1, 2, 4, 8, 12]; NLAGS = 4; PRIMARY_H = 4; LEARNERS = ["elastic_net", "linear+lightgbm"]
PC_VARS = ["P", "SSRD", "WS", "VPD", "SM1", "RZSM"]
CLASS = {"KONYA": "cropland", "HARRAN": "cropland", "TRAKYA": "cropland", "YENICE": "natural", "TOROS": "natural", "ARDAHAN": "natural"}
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
inp = root / "data" / "processed" / "pilot"; out = root / "results"; (out / "tables").mkdir(parents=True, exist_ok=True)
files = sorted(inp.glob("*_hourly.parquet")); print(len(files), "hourly files")
W, inv, qc, desc, pcs, dml = {}, [], [], [], [], []
for f in files:
    site = f.stem.replace("_hourly", "")
    h = pd.read_parquet(f)
    tcol = [c for c in h.columns if c.lower() in ("time", "valid_time", "time_utc")][0]
    h.index = pd.to_datetime(h[tcol], utc=True); h = h.drop(columns=[tcol]).sort_index().astype("float64")
    acc = {v: audit_accumulation(h[v].loc["2000-01-01":"2000-12-31"])["status"] for v in ["tp", "ssrd", "sf"] if v in h}
    inv.append({"site": site, "start": str(h.index.min()), "end": str(h.index.max()), "n_hours": len(h),
                "dup": int(h.index.duplicated().sum()), "n_nan": int(h.isna().sum().sum()), **{f"acc_{k}": v for k, v in acc.items()}})
    if acc.get("tp") == "looks_accumulated" or acc.get("ssrd") == "looks_accumulated":
        print(site, "flux looks accumulated -> NOT aggregated", acc); continue
    qc.append({"site": site, **vpd_qc(vpd_kpa(h["t2m"].values - 273.15, h["d2m"].values - 273.15), -0.05)})
    d = hourly_to_daily(h).loc[START:END]; d.to_parquet(inp / f"{site}_daily.parquet")
    phys = d.drop(columns=["n_hours", "VPD_neg_hours"])
    mu, sd = doy_climatology(phys, REF[0], REF[1], 31)
    w = daily_to_weekly(anomalies(phys, mu)).join(daily_to_weekly(phys).add_suffix("_abs"))
    w.to_parquet(inp / f"{site}_weekly_anom.parquet"); W[site] = w
    from statsmodels.tsa.stattools import acf
    for v in ["VPD", "P", "RZSM", "SM1", "SM4"]:
        s = w[v].dropna(); ac = acf(s, nlags=26, fft=True)
        desc.append({"site": site, "var": v, "abs_mean": w[v + "_abs"].mean(), "abs_sd": w[v + "_abs"].std(), "anom_sd": s.std(),
                     "acf1": ac[1], "acf4": ac[4], "efold_w": int(np.argmax(ac < np.exp(-1))) if (ac < np.exp(-1)).any() else 99})
    _, links = run_pcmciplus(w[PC_VARS].loc[START:END], PC_VARS, tau_max=8, pc_alpha=0.05, alpha_level=0.05, fdr="fdr_bh")
    links.insert(0, "site", site); pcs.append(links)
    for hh in HORIZONS:
        des = build_design(w.loc[START:END], "VPD", "RZSM", hh, ["P", "SSRD", "WS"], PC_VARS, NLAGS)
        folds = blocked_purged_folds(len(des), 5, hh + NLAGS + 4)
        for ln in LEARNERS:
            e = dml_plr(des, make_learner(ln, SEED), make_learner(ln, SEED), folds, hac_lag=hh + 4, scale=0.1)
            dml.append({"site": site, "h_weeks": hh, "learner": ln, **{k: e[k] for k in ["theta", "se_hac", "se_iid", "ci_low", "ci_high", "p_value",
                        "n", "n_eff_score", "share_treatment_var_left", "oof_r2_outcome", "oof_r2_treatment"]}})
    print(site, "done", flush=True)
pd.DataFrame(inv).to_csv(out / "tables" / "pilot_inventory.csv", index=False)
pd.DataFrame(qc).to_csv(out / "tables" / "pilot_vpd_qc.csv", index=False)
pd.DataFrame(desc).to_csv(out / "tables" / "pilot_descriptives.csv", index=False)
P = pd.concat(pcs); P.to_csv(out / "tables" / "pilot_pcmciplus_links.csv", index=False)
D = pd.DataFrame(dml); D["units"] = "m3/m3 per 0.1 kPa"; D["status"] = "PILOT DIAGNOSTIC - not a result"
D.to_csv(out / "tables" / "pilot_dml_theta.csv", index=False)
prim = D[(D.learner == "elastic_net") & (D.h_weeks == PRIMARY_H)].copy()
prim["group"] = prim.site.map(lambda s: CLASS.get(s.split("_")[0], "?"))
g = prim.groupby("group").apply(lambda x: pd.Series({"theta": np.average(x.theta, weights=1 / x.se_hac ** 2),
                                                     "se_hac": np.sqrt(1 / np.sum(1 / x.se_hac ** 2)), "n_sites": len(x)}))
con = difference_ci(g.loc["cropland"], g.loc["natural"]) if {"cropland", "natural"} <= set(g.index) else {}
json.dump({"groups": g.to_dict(), "crop_minus_natural": con, "python": platform.python_version(),
           "finished": datetime.datetime.now(datetime.timezone.utc).isoformat()}, open(out / "tables" / "pilot_contrast.json", "w"), indent=1, default=float)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print("\n=== INVENTORY\n", pd.DataFrame(inv).to_string())
print("\n=== VPD QC\n", pd.DataFrame(qc).round(4).to_string())
print("\n=== DESCRIPTIVES\n", pd.DataFrame(desc).round(4).to_string())
vs = P[P.source.isin(["VPD", "RZSM", "SM1"]) & P.target.isin(["VPD", "RZSM", "SM1"]) & (P.source != P.target)]
print("\n=== PCMCI+ links among VPD/SM1/RZSM\n", vs.round(4).to_string())
print("\n=== DML\n", D.drop(columns=["units", "status"]).round(5).to_string())
print("\n=== CONTRAST (h=4, elastic_net)\n", g.round(5).to_string(), "\n", {k: round(float(v), 5) for k, v in con.items()})
