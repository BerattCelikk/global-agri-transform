# COLUMNS — data dictionary

Units: SI unless stated. Anomalies = deviation from a 1981–2010 day-of-year climatology (31-day circular smoothing),
computed daily and averaged to W-SUN weeks (ERA5-Land; CCI: 1991–2020 climatology, flag = 0 only). θ is per +0.1 kPa VPD anomaly.

## series/weekly/<site_id>.csv (one file per site, 1958–2024)

Columns without suffix are weekly ANOMALIES; columns with suffix `_abs` are weekly means of the absolute values (same units).

| column | meaning (unit) |
|---|---|
| week_end | Week label: last day (Sunday) of the W-SUN week (date). Weeks need ≥6 valid days. |
| T / T_abs | 2 m air temperature (°C) |
| Td / Td_abs | 2 m dew-point temperature (°C) |
| Tmax / Tmax_abs | daily maximum 2 m temperature, weekly mean (°C) |
| VPD / VPD_abs | vapour pressure deficit, daily mean of hourly values (kPa) |
| VPDmax / VPDmax_abs | daily maximum VPD, weekly mean (kPa) |
| VPDday / VPDday_abs | mean VPD over daylight hours (SSRD > 0) (kPa) |
| SSRD / SSRD_abs | surface solar radiation downwards (MJ m⁻² d⁻¹) |
| P / P_abs | total precipitation (mm d⁻¹) |
| WS / WS_abs | 10 m wind speed from u10, v10 (m s⁻¹) |
| SM1 / SM1_abs | volumetric soil water, layer 1, 0–7 cm (m³ m⁻³) |
| SM2 / SM2_abs | volumetric soil water, layer 2, 7–28 cm (m³ m⁻³) |
| SM3 / SM3_abs | volumetric soil water, layer 3, 28–100 cm (m³ m⁻³) |
| SM4 / SM4_abs | volumetric soil water, layer 4, 100–289 cm (m³ m⁻³) |
| SNOWFALL / SNOWFALL_abs | snowfall (mm water equivalent d⁻¹) |
| SNOWDEPTH / SNOWDEPTH_abs | snow depth (m of water equivalent, ERA5-Land sde) |
| RZSM / RZSM_abs | root-zone soil moisture 0–100 cm = (7·SM1 + 21·SM2 + 72·SM3)/100 (m³ m⁻³) |

## series/cci_daily/<site_id>.csv (ESA CCI SM, 1978-11-01..2024-12-31)

| column | meaning (unit) |
|---|---|
| date | UTC calendar day |
| sm | ESA CCI SM COMBINED v09.2 volumetric soil moisture (m³ m⁻³); use only rows with flag = 0 |
| flag | CCI quality flag (bit field; 0 = valid, used in the analysis) |
| sm_uncertainty | CCI soil moisture uncertainty (m³ m⁻³) |
| dnflag | CCI day/night flag (1 day, 2 night) |
| mode | CCI orbit mode flag (1 ascending, 2 descending) |
| sensor | CCI sensor bit field (see CCI product user guide) |

## preregistration/checksums_prereg.csv

| column | meaning |
|---|---|
| file | file path of the pre-registration document |
| sha256 | SHA-256 of that file at registration |
| recorded_utc | time the hash was recorded (UTC) |

## preregistration/points_batch1_preregistered.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lat | latitude / longitude (degrees, WGS84) |
| lon | latitude / longitude (degrees, WGS84) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |

## results/batch1_dml_E1B.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |

## results/cci_coverage.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| cell_lat | CCI 0.25° cell centre (degrees) |
| cell_lon | CCI 0.25° cell centre (degrees) |
| dist_km | distance ERA5-Land point to CCI cell centre |
| first_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| last_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| n_days | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| share_valid_all | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| valid_1970s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1980s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1990s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2000s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2010s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2020s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| low_n | flag: fewer than 300 valid CCI weeks |
| cell_rule | CCI cell choice: tie_break_prereg (pre-registered) or nearest_land_deviation (documented deviation 2026-11-29) |
| deviation_point | TRUE for the coastal points re-mapped under the documented deviation |

## results/cci_coverage_coastal5.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| cell_lat | CCI 0.25° cell centre (degrees) |
| cell_lon | CCI 0.25° cell centre (degrees) |
| dist_km | distance ERA5-Land point to CCI cell centre |
| first_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| last_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| n_days | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| share_valid_all | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| valid_1970s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1980s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1990s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2000s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2010s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2020s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| low_n | flag: fewer than 300 valid CCI weeks |

## results/cci_coverage_prereg_run.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| cell_lat | CCI 0.25° cell centre (degrees) |
| cell_lon | CCI 0.25° cell centre (degrees) |
| dist_km | distance ERA5-Land point to CCI cell centre |
| first_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| last_day | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| n_days | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| share_valid_all | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| valid_1970s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1980s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_1990s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2000s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2010s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_2020s | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_DJF_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_JJA_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_MAM_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_SON_1991_2024 | share of valid CCI days by decade or season (DJF/MAM/JJA/SON) |
| valid_weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| weeks_1991_2024 | CCI coverage: days, dates, share of valid days (flag 0), weeks |
| low_n | flag: fewer than 300 valid CCI weeks |

## results/cci_dml_E1B.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| outcome_source | outcome: CCI (satellite), ERA5L_SM1 (0–7 cm) or ERA5L_RZSM (0–100 cm), on CCI-valid weeks |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| low_n | flag: fewer than 300 valid CCI weeks |
| sd_vpd | SD of the weekly VPD anomaly (kPa) |
| sd_outcome | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |
| cell_rule | CCI cell choice: tie_break_prereg (pre-registered) or nearest_land_deviation (documented deviation 2026-11-29) |
| deviation_point | TRUE for the coastal points re-mapped under the documented deviation |

## results/cci_dml_E1B_coastal5.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| outcome_source | outcome: CCI (satellite), ERA5L_SM1 (0–7 cm) or ERA5L_RZSM (0–100 cm), on CCI-valid weeks |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| low_n | flag: fewer than 300 valid CCI weeks |
| sd_vpd | SD of the weekly VPD anomaly (kPa) |
| sd_outcome | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |

## results/cci_dml_E1B_prereg_run.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| outcome_source | outcome: CCI (satellite), ERA5L_SM1 (0–7 cm) or ERA5L_RZSM (0–100 cm), on CCI-valid weeks |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| low_n | flag: fewer than 300 valid CCI weeks |
| sd_vpd | SD of the weekly VPD anomaly (kPa) |
| sd_outcome | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |

## results/cci_sample_check.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| deviation_point | TRUE for the coastal points re-mapped under the documented deviation |
| outcome_source | outcome: CCI (satellite), ERA5L_SM1 (0–7 cm) or ERA5L_RZSM (0–100 cm), on CCI-valid weeks |
| sample | all_weeks (1991–2024) or cci_weeks (CCI-valid weeks only) |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| sd_vpd | SD of the weekly VPD anomaly (kPa) |
| sd_outcome | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |

## results/climate_lc_model.csv

| column | meaning |
|---|---|
| h | horizon h in weeks (outcome at t+h) |
| primary_h | TRUE for pre-specified primary rows |
| model | lc_only or lc_plus_climate |
| estimator | WLS (weights 1/SE²) or OLS |
| term | regression term (lc_* vs cropland; z_* = z-scored site mean) |
| coef | regression coefficient (SD per SD of the standardised effect) |
| se_hc3 | HC3 robust standard error |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| r2 | R² of the model |

## results/climate_lc_model_inputs.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |
| se_std | SE of the standardised effect |
| mean_VPD | site mean 1958–2024 of VPD (kPa) / precipitation (mm d⁻¹) / RZSM (m³ m⁻³) |
| mean_P | site mean 1958–2024 of VPD (kPa) / precipitation (mm d⁻¹) / RZSM (m³ m⁻³) |
| mean_RZSM | site mean 1958–2024 of VPD (kPa) / precipitation (mm d⁻¹) / RZSM (m³ m⁻³) |
| elevation_m | elevation from ERA5-Land orography, geopotential/9.80665 (m) |
| z_mean_VPD | z-scored (across 60 sites) version of the named site variable |
| z_mean_P | z-scored (across 60 sites) version of the named site variable |
| z_mean_RZSM | z-scored (across 60 sites) version of the named site variable |
| z_elevation_m | z-scored (across 60 sites) version of the named site variable |

## results/fig8_annual_median_anomalies.csv

| column | meaning |
|---|---|
| year | calendar year |
| vpd_med | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |
| vpd_q25 | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |
| vpd_q75 | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |
| rz_med | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |
| rz_q25 | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |
| rz_q75 | annual median / quartiles across 60 sites of the weekly anomaly (VPD kPa; RZSM m³ m⁻³) |

## results/H6_period_dml.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| period | hist = 1965–1994, recent = 1995–2024 |
| h | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| std_effect | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |
| se_std | SE of the standardised effect |

## results/H6_point_deltas.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| h | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| se_hac_hist | value in the historical / recent period |
| se_hac_recent | value in the historical / recent period |
| se_std_hist | SE of the standardised effect |
| se_std_recent | SE of the standardised effect |
| std_effect_hist | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |
| std_effect_recent | standardised effect = θ·(SD of VPD anomaly / 0.1)/SD of outcome anomaly (SD per SD) |
| theta_hist | value in the historical / recent period |
| theta_recent | value in the historical / recent period |
| delta | Δθ = θ_recent − θ_hist (positive = weaker drying response recently) |
| se_delta | SE of Δ = √(SE_hist² + SE_recent²) |
| delta_std | Δ standardised effect |
| se_delta_std | SE of Δ = √(SE_hist² + SE_recent²) |

## results/H6_summary.csv

| column | meaning |
|---|---|
| h | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| group | land-cover class (cropland, forest, grass_shrub) or 'all' |
| metric | delta_theta or delta_std_effect |
| primary | TRUE for pre-specified primary rows |
| n_points | counts of sites |
| median | summary statistic across sites of the quantity named in the row |
| q25 | summary statistic across sites of the quantity named in the row |
| q75 | summary statistic across sites of the quantity named in the row |
| share_lt0 | share of sites with Δ < 0 |
| p_sign | p-value: sign test / Wilcoxon signed-rank / inverse-variance pooled z-test |
| p_wilcoxon | p-value: sign test / Wilcoxon signed-rank / inverse-variance pooled z-test |
| pooled | inverse-variance pooled Δ and its SE |
| pooled_se | inverse-variance pooled Δ and its SE |
| p_pooled | p-value: sign test / Wilcoxon signed-rank / inverse-variance pooled z-test |
| median_theta_hist | median θ across sites in the period |
| median_theta_recent | median θ across sites in the period |
| median_d_sd_vpd_anom | change in SD of weekly VPD anomaly, recent − hist (kPa) |
| median_d_mean_vpd_abs | change in mean VPD, recent − hist (kPa) |
| q_sign | Benjamini–Hochberg q (24 primary H6 tests) |
| q_wilcoxon | Benjamini–Hochberg q (24 primary H6 tests) |
| q_pooled | Benjamini–Hochberg q (24 primary H6 tests) |
| note | NUMBERS/metadata fields: see NUMBERS.md header |

## results/H6_vpd_change.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| sd_vpd_anom_hist | SD of the weekly VPD anomaly (kPa) |
| sd_vpd_anom_recent | SD of the weekly VPD anomaly (kPa) |
| mean_vpd_abs_hist | mean VPD in the period (kPa) |
| mean_vpd_abs_recent | mean VPD in the period (kPa) |
| d_sd_vpd_anom | change in SD of weekly VPD anomaly, recent − hist (kPa) |
| d_mean_vpd_abs | change in mean VPD, recent − hist (kPa) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |

## results/literature_comparison.csv

| column | meaning |
|---|---|
| citation | literature comparison fields (see literature_comparison.md) |
| doi | literature comparison fields (see literature_comparison.md) |
| region | literature comparison fields (see literature_comparison.md) |
| period | hist = 1965–1994, recent = 1995–2024 |
| data | literature comparison fields (see literature_comparison.md) |
| method | literature comparison fields (see literature_comparison.md) |
| response_depth | literature comparison fields (see literature_comparison.md) |
| timescale_lag | literature comparison fields (see literature_comparison.md) |
| vpd_direction | literature comparison fields (see literature_comparison.md) |
| magnitude_as_stated | literature comparison fields (see literature_comparison.md) |
| verbatim_quote | literature comparison fields (see literature_comparison.md) |
| quote_location | literature comparison fields (see literature_comparison.md) |
| access | literature comparison fields (see literature_comparison.md) |
| ours_compared | literature comparison fields (see literature_comparison.md) |
| classification | literature comparison fields (see literature_comparison.md) |
| reason | literature comparison fields (see literature_comparison.md) |
| ours_number | literature comparison fields (see literature_comparison.md) |
| quote_words | literature comparison fields (see literature_comparison.md) |

## results/NUMBERS.csv

| column | meaning |
|---|---|
| id | NUMBERS/metadata fields: see NUMBERS.md header |
| section | NUMBERS/metadata fields: see NUMBERS.md header |
| label | NUMBERS/metadata fields: see NUMBERS.md header |
| value | NUMBERS/metadata fields: see NUMBERS.md header |
| n | number of weekly rows (or sites, in summaries) |
| units | NUMBERS/metadata fields: see NUMBERS.md header |
| source | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| filter | NUMBERS/metadata fields: see NUMBERS.md header |
| protocol | NUMBERS/metadata fields: see NUMBERS.md header |
| status | NUMBERS/metadata fields: see NUMBERS.md header |
| evidence | NUMBERS/metadata fields: see NUMBERS.md header |
| note | NUMBERS/metadata fields: see NUMBERS.md header |

## results/pilot_descriptives.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| var | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| abs_mean | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| abs_sd | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| anom_sd | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| acf1 | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| acf4 | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |
| efold_w | pilot descriptives: variable, mean/SD of absolute and anomaly series, autocorrelation at lag 1/4, e-folding time (weeks) |

## results/pilot_dml_E1B.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| h_weeks | horizon h in weeks (outcome at t+h) |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| share_treatment_var_left | share of VPD-anomaly variance left after removing the confounder prediction |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| units | NUMBERS/metadata fields: see NUMBERS.md header |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/pilot_dml_sensitivity_future_forcing.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| h_weeks | horizon h in weeks (outcome at t+h) |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| share_treatment_var_left | share of VPD-anomaly variance left after removing the confounder prediction |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/pilot_dml_theta.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| h_weeks | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| se_iid | i.i.d. standard error of θ |
| ci_low | 95% confidence limits (normal, HAC SE) |
| ci_high | 95% confidence limits (normal, HAC SE) |
| p_value | two-sided p-value |
| n | number of weekly rows (or sites, in summaries) |
| n_eff_score | effective sample size of the orthogonal score (lag-1 autocorrelation adjusted) |
| share_treatment_var_left | share of VPD-anomaly variance left after removing the confounder prediction |
| oof_r2_outcome | out-of-fold R² of the nuisance model for the outcome / treatment |
| oof_r2_treatment | out-of-fold R² of the nuisance model for the outcome / treatment |
| units | NUMBERS/metadata fields: see NUMBERS.md header |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/pilot_inventory.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| start | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| end | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| n_hours | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| dup | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| n_nan | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| acc_tp | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| acc_ssrd | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| acc_sf | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |

## results/pilot_pcmciplus_links.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| source | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| target | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| lag | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| edge | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| mci | pilot PCMCI+ link: source, target, lag (weeks), edge type, MCI partial correlation |
| p | two-sided p-value |

## results/pilot_vpd_qc.csv

| column | meaning |
|---|---|
| site | site identifier (see sites/site_list.csv) |
| n | number of weekly rows (or sites, in summaries) |
| n_nan | pilot inventory: record start/end, hours, duplicates, missing, accumulation check of tp/ssrd/sf |
| n_negative | counts of sites |
| n_below_tolerance | pilot VPD QC counts |
| min | summary statistic across sites of the quantity named in the row |
| max | summary statistic across sites of the quantity named in the row |

## results/posthoc_magnitude_dry_summer.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| dry_year | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| week_T | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| jja_mean_vpd_anom_kPa | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| C_m3m3 | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| C_mm_0_100cm | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| obs_rzsm_anom_T | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| ratio_C_obs | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| C_in_sd_rzsm | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| sd_rzsm_anom | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| sd_vpd_anom | SD of the weekly VPD anomaly (kPa) |
| oneweek_1sd_h2_m3m3 | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| oneweek_1sd_h2_mm | first post-hoc magnitude variant (logs/posthoc_2026-11-30...): same quantities as B3/B1 |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/posthoc_sensitivity_CH.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| h | horizon h in weeks (outcome at t+h) |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| t_hac | t = θ/SE_HAC |
| dof | degrees of freedom used in the sensitivity formulas |
| partial_R2_Y_D | partial R² of VPD with RZSM given X = t²/(t²+df) |
| RV_q1 | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| RV_q1_alpha05 | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| R2_D_P_t0 | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_P_t0 | partial R² of the benchmark covariate with RZSM given VPD and the others |
| adj_P_t0_k1 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| adj_P_t0_k3 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| R2_D_VPD_lag1 | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_VPD_lag1 | partial R² of the benchmark covariate with RZSM given VPD and the others |
| adj_VPD_lag1_k1 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| adj_VPD_lag1_k3 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| R2_D_SM1_lag1 | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_SM1_lag1 | partial R² of the benchmark covariate with RZSM given VPD and the others |
| adj_SM1_lag1_k1 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| adj_SM1_lag1_k3 | bound-adjusted θ for a confounder k× as strong as the benchmark |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/practical_magnitude_sites.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| sd_vpd_anom | SD of the weekly VPD anomaly (kPa) |
| sd_rzsm_anom | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| sd_rzsm_endaug_interannual | SD of the outcome / RZSM anomaly (m³ m⁻³) |
| B1_h2_mm_per_0p1kPa | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B1_h2_mm_per_1sdVPD | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B1_h2_frac_sd_rzsm_per_1sdVPD | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B1_h4_mm_per_0p1kPa | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B1_h4_mm_per_1sdVPD | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B1_h4_frac_sd_rzsm_per_1sdVPD | B1 unit conversion: effect in mm (0–100 cm) per 0.1 kPa or per 1 SD VPD, or as fraction of RZSM SD |
| B2_A90_kPa | B2 sustained 90th-percentile summer VPD anomaly (A90, kPa) for 13 weeks: implied end-of-August RZSM change (m³ m⁻³, mm, fraction of interannual SD) |
| B2_C_m3m3 | B2 sustained 90th-percentile summer VPD anomaly (A90, kPa) for 13 weeks: implied end-of-August RZSM change (m³ m⁻³, mm, fraction of interannual SD) |
| B2_C_mm | B2 sustained 90th-percentile summer VPD anomaly (A90, kPa) for 13 weeks: implied end-of-August RZSM change (m³ m⁻³, mm, fraction of interannual SD) |
| B2_C_frac_sd_endaug | B2 sustained 90th-percentile summer VPD anomaly (A90, kPa) for 13 weeks: implied end-of-August RZSM change (m³ m⁻³, mm, fraction of interannual SD) |
| B3_dry_year | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_jja_mean_vpd_anom_kPa | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_end_week | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_C_m3m3 | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_C_mm | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_obs_endaug_rzsm_anom_m3m3 | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_obs_mm | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_ratio_C_obs | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_n_weeks_used | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| B3_n_weeks_lag_gt12 | B3 driest summer: year, JJA mean VPD anomaly (kPa), implied (C) and observed end-of-August RZSM anomaly (m³ m⁻³, mm), ratio C/obs, weeks used |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/practical_magnitude_summary.csv

| column | meaning |
|---|---|
| class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| quantity | name of the summarised quantity (B1_/B2_/B3_ prefixes as above) |
| n | number of weekly rows (or sites, in summaries) |
| median | summary statistic across sites of the quantity named in the row |
| q25 | summary statistic across sites of the quantity named in the row |
| q75 | summary statistic across sites of the quantity named in the row |
| min | summary statistic across sites of the quantity named in the row |
| max | summary statistic across sites of the quantity named in the row |

## results/sens_ch_sites.csv

| column | meaning |
|---|---|
| point_id | site identifier (see sites/site_list.csv) |
| lc_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| h | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| se_hac | Newey–West HAC standard error of θ (lag h+4), same unit as θ |
| t | t = θ/SE_HAC |
| df | degrees of freedom used in the sensitivity formulas |
| R2yd | partial R² of VPD with RZSM given X = t²/(t²+df) |
| RV | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| RV_alpha | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| theta_matches_table | refit reproduced the published θ and SE |
| significant | |t| ≥ 1.96 |
| R2_D_P_t | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_P_t | partial R² of the benchmark covariate with RZSM given VPD and the others |
| P_t_k1_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| P_t_k1_R2YZ | implied partial R² of that confounder with RZSM |
| P_t_k1_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| P_t_k1_adj_t | bound-adjusted t |
| P_t_k1_sign_over | sign overturned by that confounder (flag or count) |
| P_t_k1_sig_over | significance overturned (flag or count) |
| P_t_k2_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| P_t_k2_R2YZ | implied partial R² of that confounder with RZSM |
| P_t_k2_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| P_t_k2_adj_t | bound-adjusted t |
| P_t_k2_sign_over | sign overturned by that confounder (flag or count) |
| P_t_k2_sig_over | significance overturned (flag or count) |
| P_t_k3_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| P_t_k3_R2YZ | implied partial R² of that confounder with RZSM |
| P_t_k3_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| P_t_k3_adj_t | bound-adjusted t |
| P_t_k3_sign_over | sign overturned by that confounder (flag or count) |
| P_t_k3_sig_over | significance overturned (flag or count) |
| R2_D_RZSM_lag1 | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_RZSM_lag1 | partial R² of the benchmark covariate with RZSM given VPD and the others |
| RZSM_lag1_k1_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| RZSM_lag1_k1_R2YZ | implied partial R² of that confounder with RZSM |
| RZSM_lag1_k1_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| RZSM_lag1_k1_adj_t | bound-adjusted t |
| RZSM_lag1_k1_sign_over | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k1_sig_over | significance overturned (flag or count) |
| RZSM_lag1_k2_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| RZSM_lag1_k2_R2YZ | implied partial R² of that confounder with RZSM |
| RZSM_lag1_k2_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| RZSM_lag1_k2_adj_t | bound-adjusted t |
| RZSM_lag1_k2_sign_over | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k2_sig_over | significance overturned (flag or count) |
| RZSM_lag1_k3_R2DZ | implied partial R² of a confounder k× the benchmark with VPD |
| RZSM_lag1_k3_R2YZ | implied partial R² of that confounder with RZSM |
| RZSM_lag1_k3_adj | bound-adjusted θ for a confounder k× as strong as the benchmark |
| RZSM_lag1_k3_adj_t | bound-adjusted t |
| RZSM_lag1_k3_sign_over | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k3_sig_over | significance overturned (flag or count) |
| status | NUMBERS/metadata fields: see NUMBERS.md header |

## results/sens_ch_summary.csv

| column | meaning |
|---|---|
| h | horizon h in weeks (outcome at t+h) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| n_sites | counts of sites |
| n_negative | counts of sites |
| n_significant | counts of sites |
| RV_median | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| RV_min | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| RV_alpha_median | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| RV_alpha_min | Cinelli–Hazlett robustness value (q = 1); _alpha: for losing significance at α = 0.05 |
| R2yd_median | partial R² of VPD with RZSM given X = t²/(t²+df) |
| R2_D_P_t_median | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_P_t_median | partial R² of the benchmark covariate with RZSM given VPD and the others |
| P_t_k1_sign_overturned | sign overturned by that confounder (flag or count) |
| P_t_k1_sig_overturned | significance overturned (flag or count) |
| P_t_k1_undefined | count of undefined bounds |
| P_t_k2_sign_overturned | sign overturned by that confounder (flag or count) |
| P_t_k2_sig_overturned | significance overturned (flag or count) |
| P_t_k2_undefined | count of undefined bounds |
| P_t_k3_sign_overturned | sign overturned by that confounder (flag or count) |
| P_t_k3_sig_overturned | significance overturned (flag or count) |
| P_t_k3_undefined | count of undefined bounds |
| R2_D_RZSM_lag1_median | partial R² of the named benchmark covariate with VPD given the other covariates |
| R2_Y_RZSM_lag1_median | partial R² of the benchmark covariate with RZSM given VPD and the others |
| RZSM_lag1_k1_sign_overturned | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k1_sig_overturned | significance overturned (flag or count) |
| RZSM_lag1_k1_undefined | count of undefined bounds |
| RZSM_lag1_k2_sign_overturned | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k2_sig_overturned | significance overturned (flag or count) |
| RZSM_lag1_k2_undefined | count of undefined bounds |
| RZSM_lag1_k3_sign_overturned | sign overturned by that confounder (flag or count) |
| RZSM_lag1_k3_sig_overturned | significance overturned (flag or count) |
| RZSM_lag1_k3_undefined | count of undefined bounds |

## results/synthetic_future_forcing_v2_summary.csv

| column | meaning |
|---|---|
| h | horizon h in weeks (outcome at t+h) |
| spec | design: original (no future forcing), A_no_future_VPD (future P, SSRD, WS), B_primary (definition B: future P, SSRD, WS and VPD, week by week) |
| learner | nuisance learner: linear+lightgbm (primary) or elastic_net |
| mean_theta | θ, effect of a +0.1 kPa weekly VPD anomaly at week t on the outcome anomaly at week t+h (m³ m⁻³ per 0.1 kPa; negative = drying) |
| truth | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |
| emp_sd | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |
| mean_se | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |
| coverage | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |
| bias | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |
| synthetic | synthetic benchmark: true effect, bias, empirical SD, mean SE, 95% CI coverage over 12 replications, model units |

## sites/site_list.csv

Elevation: the elevation strata of the site selection used the Copernicus DEM GLO-90 cell mean (`elev_copdem90_mean_m`);
`elevation_m_era5land_orography` is the ERA5-Land model orography, used only in the cross-site model inputs and for relief in the maps.
Longitude bands (pre-registered): 1 = 25.5–30, 2 = 30–34, 3 = 34–38, 4 = 38–45.1 °E, upper limit inclusive;
`longitude_band` is taken from the stratum code used (stratum number + 1), so site CROP_39.1_30.0 at exactly 30.0 °E is in band 1.

| column | meaning |
|---|---|
| site_id | site identifier (see sites/site_list.csv) |
| role | analysis (60 pre-registered) or pilot (6) |
| lat_requested | requested latitude (°) |
| lon_requested | requested longitude (°) |
| era5land_grid_lat | ERA5-Land grid cell latitude returned by CDS (°) |
| era5land_grid_lon | ERA5-Land grid cell longitude (°) |
| land_cover_class | land-cover class (cropland, forest, grass_shrub) or 'all' |
| land_cover_source | source of the land-cover class |
| stratum | pre-registered sampling stratum: elevation tercile (low/mid/high) _ longitude band index (0-based: band = number + 1); 'pilot' for pilot sites |
| mean_vpd_kPa_1958_2024 | site mean VPD (kPa) |
| mean_precip_mm_per_day_1958_2024 | site mean precipitation (mm d⁻¹) |
| mean_rzsm_m3m3_1958_2024 | site mean RZSM (m³ m⁻³) |
| elevation_m_era5land_orography | elevation from ERA5-Land orography, geopotential/9.80665 (m) |
| cci_cell_lat | matched CCI cell centre latitude (°) |
| cci_cell_lon | matched CCI cell centre longitude (°) |
| cci_cell_dist_km | distance to CCI cell centre (km) |
| cci_cell_rule | tie_break_prereg or nearest_land_deviation |
| elev_copdem90_mean_m | Copernicus DEM GLO-90 mean elevation of the site's 0.1° cell (m); used for the elevation strata (low/mid/high tercile) |
| elev_copdem90_sd_m | Copernicus DEM GLO-90 standard deviation of elevation within the 0.1° cell (m) |
| wc_crop | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as cropland (class 40); cropland sites have ≥ 0.6 |
| wc_tree | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as tree cover (class 10); forest sites have ≥ 0.6 |
| wc_grass | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as grassland (class 30); grass_shrub sites have wc_grass + wc_shrub ≥ 0.6 |
| wc_shrub | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as shrubland (class 20) |
| longitude_band | pre-registered longitude band 1–4 (= stratum number + 1; bands in the note above); empty for pilot sites |

## sites/turkiye_grid_0p1_static.csv

| column | meaning |
|---|---|
| lat | cell centre latitude (°, 0.1° grid = ERA5-Land grid) |
| lon | cell centre longitude (°) |
| cell_id | cell identifier lat_lon |
| elev_mean_m | Copernicus DEM GLO-90 mean elevation in the cell (m) |
| elev_sd_m | Copernicus DEM GLO-90 elevation standard deviation (m) |
| slope_mean_deg | mean slope from Copernicus DEM GLO-90 (degrees) |
| dem_px | number of DEM pixels in the cell |
| wc_valid_px | number of valid WorldCover pixels in the cell |
| wc_tree | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as tree cover |
| wc_shrub | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as shrubland |
| wc_grass | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as grassland |
| wc_crop | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as cropland |
| wc_built | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as built-up |
| wc_bare | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as bare / sparse vegetation |
| wc_snow | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as snow and ice |
| wc_water | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as permanent water |
| wc_wetland | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as herbaceous wetland |
| wc_mangrove | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as mangroves |
| wc_moss | ESA WorldCover 2021 v200 fraction of valid 10 m pixels in the 0.1° cell classed as moss and lichen |

