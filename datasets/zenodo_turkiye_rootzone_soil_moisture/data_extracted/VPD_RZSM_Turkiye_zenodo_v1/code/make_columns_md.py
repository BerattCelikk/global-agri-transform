r"""Write COLUMNS.md for every CSV in the deposit folder (pattern-based dictionary; unmatched columns are listed).
Usage: py -X utf8 scripts\make_columns_md.py <deposit_folder>
"""
import sys, re
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1])
TH = "θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying)"
W = {  # weekly series (series/weekly/<site>.csv): anomalies unless suffix _abs
 "week_end": "Week label: last day (Sunday) of the W-SUN week (date). Weeks need ≥6 valid days.",
 "T": "2 m air temperature (°C)", "Td": "2 m dew-point temperature (°C)", "Tmax": "daily maximum 2 m temperature, weekly mean (°C)",
 "VPD": "vapour pressure deficit, daily mean of hourly values (kPa)", "VPDmax": "daily maximum VPD, weekly mean (kPa)",
 "VPDday": "mean VPD over daylight hours (SSRD > 0) (kPa)", "SSRD": "surface solar radiation downwards (MJ m⁻² d⁻¹)",
 "P": "total precipitation (mm d⁻¹)", "WS": "10 m wind speed from u10, v10 (m s⁻¹)",
 "SM1": "volumetric soil water, layer 1, 0–7 cm (m³ m⁻³)", "SM2": "volumetric soil water, layer 2, 7–28 cm (m³ m⁻³)",
 "SM3": "volumetric soil water, layer 3, 28–100 cm (m³ m⁻³)", "SM4": "volumetric soil water, layer 4, 100–289 cm (m³ m⁻³)",
 "SNOWFALL": "snowfall (mm water equivalent d⁻¹)", "SNOWDEPTH": "snow depth (m of water equivalent, ERA5-Land sde)",
 "RZSM": "root-zone soil moisture 0–100 cm = (7·SM1 + 21·SM2 + 72·SM3)/100 (m³ m⁻³)"}
CCI = {"date": "UTC calendar day", "sm": "ESA CCI SM COMBINED v09.2 volumetric soil moisture (m³ m⁻³); use only rows with flag = 0",
       "flag": "CCI quality flag (bit field; 0 = valid, used in the analysis)", "sm_uncertainty": "CCI soil moisture uncertainty (m³ m⁻³)",
       "dnflag": "CCI day/night flag (1 day, 2 night)", "mode": "CCI orbit mode flag (1 ascending, 2 descending)", "sensor": "CCI sensor bit field (see CCI product user guide)"}
R = [  # (regex, description) for result tables, first match wins
 (r"^(point_id|site|site_id)$", "site identifier (see sites/site_list.csv)"), (r"^lc_class$|^land_cover_class$|^class$|^group$", "land-cover class (cropland, forest, grass_shrub) or 'all'"),
 (r"^stratum$", "pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites"),
 (r"^spec$", "design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week)"),
 (r"^learner$", "nuisance learner: linear+lightgbm (primary) or elastic_net"), (r"^(h|h_weeks)$", "horizon h in weeks (outcome at t+h)"),
 (r"^theta$|^mean_theta$", TH), (r"^se_hac$", "Newey–West HAC standard error of θ (lag h+4), same unit as θ"), (r"^se_iid$", "i.i.d. standard error of θ"),
 (r"^ci_low$|^ci_high$", "95% confidence limits (normal, HAC SE)"), (r"^p_value$|^p$", "two-sided p-value"), (r"^n$", "number of weekly rows (or sites, in summaries)"),
 (r"^n_eff_score$", "effective sample size of the orthogonal score (lag-1 autocorrelation adjusted)"),
 (r"^share_treatment_var_left$", "share of VPD-anomaly variance left after removing the confounder prediction"),
 (r"^oof_r2_(outcome|treatment)$", "out-of-fold R² of the nuisance model for the outcome / treatment"),
 (r"^std_effect", "standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD)"), (r"^se_std", "SE of the standardised effect"),
 (r"^sd_vpd|^sd_vpd_anom", "SD of the weekly VPD anomaly (kPa)"), (r"^sd_outcome$|^sd_rzsm", "SD of the outcome / RZSM anomaly (m³ m⁻³)"),
 (r"^outcome_source$", "outcome: CCI (satellite), ERA5L_SM1 (0–7 cm) or ERA5L_RZSM (0–100 cm), on CCI-valid weeks"),
 (r"^sample$", "all_weeks (1991–2024) or cci_weeks (CCI-valid weeks only)"), (r"^low_n$", "flag: fewer than 300 valid CCI weeks"),
 (r"^cell_rule$", "CCI cell choice: tie_break_prereg (pre-registered) or nearest_land_deviation (documented deviation 2026-11-29)"),
 (r"^deviation_point$", "TRUE for the coastal points re-mapped under the documented deviation"),
 (r"^(cell_lat|cell_lon|prereg_cell_lat|prereg_cell_lon)$", "CCI 0.25° cell centre (degrees)"), (r"^dist_(deg|km)$", "distance ERA5-Land point to CCI cell centre"),
 (r"^(lat|lon)$", "latitude / longitude (degrees, WGS84)"), (r"^period$", "hist = 1965–1994, recent = 1995–2024"),
 (r"^(theta|std_effect|se_hac|se_std)_(hist|recent)$", "value in the historical / recent period"), (r"^delta$", "Δθ = θ_recent − θ_hist (positive = weaker drying response recently)"),
 (r"^delta_std$", "Δ standardised effect"), (r"^se_delta", "SE of Δ = √(SE_hist² + SE_recent²)"),
 (r"^median$|^q25$|^q75$|^min$|^max$", "summary statistic across sites of the quantity named in the row"), (r"^share_lt0$", "share of sites with Δ < 0"),
 (r"^p_(sign|wilcoxon|pooled)$", "p-value: sign test / Wilcoxon signed-rank / inverse-variance pooled z-test"), (r"^q_(sign|wilcoxon|pooled)$", "Benjamini–Hochberg q (24 primary H6 tests)"),
 (r"^pooled$|^pooled_se$", "inverse-variance pooled Δ and its SE"), (r"^primary$|^primary_h$", "TRUE for pre-specified primary rows"),
 (r"^metric$", "delta_theta or delta_std_effect"), (r"^(median_)?d_mean_vpd_abs$", "change in mean VPD, recent − hist (kPa)"),
 (r"^(median_)?d_sd_vpd_anom$", "change in SD of weekly VPD anomaly, recent − hist (kPa)"), (r"^mean_vpd_abs_(hist|recent)$", "mean VPD in the period (kPa)"),
 (r"^sd_vpd_anom_(hist|recent)$", "SD of weekly VPD anomaly in the period (kPa)"), (r"^median_theta_(hist|recent)$", "median θ across sites in the period"),
 (r"^model$", "lc_only or lc_plus_climate"), (r"^estimator$", "WLS (weights 1/SE²) or OLS"), (r"^term$", "regression term (lc_* vs cropland; z_* = z-scored site mean)"),
 (r"^coef$", "regression coefficient (SD per SD of the standardised effect)"), (r"^se_hc3$", "HC3 robust standard error"), (r"^r2$", "R² of the model"),
 (r"^mean_(VPD|P|RZSM)$", "site mean 1958–2024 of VPD (kPa) / precipitation (mm d⁻¹) / RZSM (m³ m⁻³)"), (r"^elevation_m", "elevation from ERA5-Land orography, geopotential/9.80665 (m)"),
 (r"^z_", "z-scored (across 60 sites) version of the named site variable"),
 (r"^(t|t_hac)$", "t = θ/SE_HAC"), (r"^(df|dof)$", "degrees of freedom used in the sensitivity formulas"), (r"^(R2yd|partial_R2_Y_D)", "partial R² of VPD with RZSM given X = t²/(t²+df)"),
 (r"^RV", "Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05"),
 (r"^R2_D_", "partial R² of the named benchmark covariate with VPD given the other covariates"), (r"^R2_Y_", "partial R² of the benchmark covariate with RZSM given VPD and the others"),
 (r"_k\d_R2DZ$", "implied partial R² of a confounder k× the benchmark with VPD"), (r"_k\d_R2YZ$", "implied partial R² of that confounder with RZSM"),
 (r"_k\d_adj$|^adj_", "bound-adjusted θ for a confounder k× as strong as the benchmark"), (r"_k\d_adj_t$", "bound-adjusted t"),
 (r"_k\d_sign_over(turned)?$", "sign overturned by that confounder (flag or count)"), (r"_k\d_sig_over(turned)?$", "significance overturned (flag or count)"),
 (r"_k\d_undefined$", "count of undefined bounds"), (r"^significant$", "|t| ≥ 1.96"), (r"^theta_matches_table$", "refit reproduced the published θ and SE"),
 (r"^n_(sites|negative|significant|points)$", "counts of sites"), (r"^(RV_|R2yd_|R2_[DY]_).*_(median|min)$", "median / minimum across sites"),
 (r"^B1_", "B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD"),
 (r"^B2_", "B2 sustained 90th-percentile summer VPD anomaly (A90, kPa) for 13 weeks: implied end-of-August RZSM change (m³ m⁻³, mm, fraction of interannual SD)"),
 (r"^B3_", "B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used"),
 (r"^(C_|ratio_C_obs|C_in_sd|obs_rzsm|oneweek|dry_year|jja_mean|week_T)", "first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1"),
 (r"^quantity$", "name of the summarised quantity (B1_/B2_/B3_ prefixes as above)"),
 (r"^(truth|bias|emp_sd|mean_se|coverage|synthetic)$", "synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units"),
 (r"^(n_days|first_day|last_day|share_valid_all|weeks_1991_2024|valid_weeks_1991_2024)$", "CCI coverage: days, dates, share of valid days (flag 0), weeks"),
 (r"^valid_", "share of valid CCI days by decade or season (DJF/MAM/JJA/SON)"),
 (r"^(vpd|rz)_(med|q25|q75)$", "annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³)"), (r"^year$", "calendar year"),
 (r"^(start|end|n_hours|dup|n_nan|acc_)", "pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf"),
 (r"^(n_negative|n_below_tolerance)$", "pilot VPD QC counts"), (r"^(var|abs_mean|abs_sd|anom_sd|acf1|acf4|efold_w)$", "pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks)"),
 (r"^(source|target|lag|edge|mci)$", "pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation"),
 (r"^file$", "file path of the pre-registration document"), (r"^sha256$", "SHA-256 of that file at registration"), (r"^recorded_utc$", "time the hash was recorded (UTC)"),
 (r"^(id|section|label|value|units|filter|protocol|status|evidence|note)$", "NUMBERS/metadata fields: see NUMBERS.md header"),
 (r"^(citation|doi|region|data|method|response_depth|timescale_lag|vpd_direction|magnitude_as_stated|verbatim_quote|quote_location|access|ours_compared|classification|reason|ours_number|quote_words)$",
  "literature comparison fields (see literature_comparison.md)"),
]
_WC = "ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as "
FS = {  # file-specific descriptions, checked before the generic rules
 "site_list.csv": {
  "elev_copdem90_mean_m": "Copernicus DEM GLO-90 mean elevation of the site's 0.1° cell (m); used for the elevation strata (low/mid/high tercile)",
  "elev_copdem90_sd_m": "Copernicus DEM GLO-90 standard deviation of elevation within the 0.1° cell (m)",
  "wc_crop": _WC + "cropland (class 40); cropland sites have ≥ 0.6", "wc_tree": _WC + "tree cover (class 10); forest sites have ≥ 0.6",
  "wc_grass": _WC + "grassland (class 30); grass_shrub sites have wc_grass + wc_shrub ≥ 0.6", "wc_shrub": _WC + "shrubland (class 20)",
  "longitude_band": "pre-registered longitude band 1–4 (= stratum number + 1; bands in the note above); empty for pilot sites"},
 "turkiye_grid_0p1_static.csv": {
  "lat": "cell centre latitude (°, 0.1° grid = ERA5-Land grid)", "lon": "cell centre longitude (°)", "cell_id": "cell identifier lat_lon",
  "elev_mean_m": "Copernicus DEM GLO-90 mean elevation in the cell (m)", "elev_sd_m": "Copernicus DEM GLO-90 elevation standard deviation (m)",
  "slope_mean_deg": "mean slope from Copernicus DEM GLO-90 (degrees)", "dem_px": "number of DEM pixels in the cell",
  "wc_valid_px": "number of valid WorldCover pixels in the cell",
  **{f"wc_{k}": _WC + v for k, v in {"tree": "tree cover", "shrub": "shrubland", "grass": "grassland", "crop": "cropland", "built": "built-up",
                                      "bare": "bare / sparse vegetation", "snow": "snow and ice", "water": "permanent water", "wetland": "herbaceous wetland",
                                      "mangrove": "mangroves", "moss": "moss and lichen"}.items()}},
}
lines = ["# COLUMNS — data dictionary", "", "Units: SI unless stated. Anomalies = deviation from a 1981–2010 day-of-year climatology (31-day circular smoothing),",
         "computed daily and averaged to W-SUN weeks (ERA5-Land; CCI: 1991–2020 climatology, flag = 0 only). θ is per +0.1 kPa VPD anomaly.", ""]
lines += ["## series/weekly/<site_id>.csv (one file per site, 1958–2024)", "", "Columns without suffix are weekly ANOMALIES; columns with suffix `_abs` are weekly means of the absolute values (same units).", "",
          "| column | meaning (unit) |", "|---|---|"] + [f"| {k} / {k}_abs | {v} |" if k != "week_end" else f"| {k} | {v} |" for k, v in W.items()] + [""]
lines += ["## series/cci_daily/<site_id>.csv (ESA CCI SM, 1978-11-01..2024-12-31)", "", "| column | meaning (unit) |", "|---|---|"] + [f"| {k} | {v} |" for k, v in CCI.items()] + [""]
unmatched = set()
for f in sorted(D.rglob("*.csv")):
    rel = f.relative_to(D).as_posix()
    if rel.startswith("series/"):
        continue
    cols = list(pd.read_csv(f, nrows=1).columns)
    lines += [f"## {rel}", "", "| column | meaning |", "|---|---|"]
    if f.name == "site_list.csv":
        lines[-2:-2] = ["Elevation: the elevation strata of the site selection used the Copernicus DEM GLO-90 cell mean (`elev_copdem90_mean_m`);",
                        "`elevation_m_era5land_orography` is the ERA5-Land model orography, used only in the cross-site model inputs and for relief in the maps.",
                        "Longitude bands (pre-registered): 1 = 25.5–30, 2 = 30–34, 3 = 34–38, 4 = 38–45.1 °E, upper limit inclusive;",
                        "`longitude_band` is taken from the stratum code used (stratum number + 1), so site CROP_39.1_30.0 at exactly 30.0 °E is in band 1.", ""]
    for c in cols:
        desc = FS.get(f.name, {}).get(c) or next((d for rx, d in R if re.search(rx, c)), None)
        if desc is None and f.name == "site_list.csv":
            desc = {"role": "analysis (60 pre-registered) or pilot (6)", "lat_requested": "requested latitude (°)", "lon_requested": "requested longitude (°)",
                    "era5land_grid_lat": "ERA5-Land grid cell latitude returned by CDS (°)", "era5land_grid_lon": "ERA5-Land grid cell longitude (°)",
                    "land_cover_source": "source of the land-cover class", "mean_vpd_kPa_1958_2024": "site mean VPD (kPa)",
                    "mean_precip_mm_per_day_1958_2024": "site mean precipitation (mm d⁻¹)", "mean_rzsm_m3m3_1958_2024": "site mean RZSM (m³ m⁻³)",
                    "elevation_m_era5land_orography": "ERA5-Land model orography (m); NOT the elevation used for stratification (see elev_copdem90_mean_m)",
                    "cci_cell_lat": "matched CCI cell centre latitude (°)", "cci_cell_lon": "matched CCI cell centre longitude (°)",
                    "cci_cell_dist_km": "distance to CCI cell centre (km)", "cci_cell_rule": "tie_break_prereg or nearest_land_deviation"}.get(c)
        if desc is None:
            desc = "see file-specific notes"; unmatched.add((rel, c))
        lines.append(f"| {c} | {desc} |")
    lines.append("")
(D / "COLUMNS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("unmatched:", len(unmatched)); [print(" ", u) for u in sorted(unmatched)]
