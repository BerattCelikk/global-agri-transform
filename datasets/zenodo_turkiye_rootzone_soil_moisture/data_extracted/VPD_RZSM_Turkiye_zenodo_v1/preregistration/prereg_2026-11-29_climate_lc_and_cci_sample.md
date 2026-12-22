# Pre-registration, 2026-11-29: (A) CCI sample check, (B) climate / land-cover model

Written before running either analysis. No estimate from A or B has been seen. (A uses as its
comparison the ERA5-Land-on-CCI-weeks estimates already reported in results\tables\cci_dml_E1B.csv;
B uses the batch-1 point estimates already reported in results\tables\batch1_dml_E1B.csv. The new
quantities — all-weeks 1991–2024 estimates and the cross-point regression — have not been computed.)

## A) CCI sample check
- Points: the 61 pre-registered CCI points + the 3 deviation points with CCI data (CROP_38.6_27.0,
  FORE_36.2_29.7, FORE_40.8_40.2), flagged deviation_point = True. 64 points.
- Estimation: E1-B exactly as scripts\cci_e1b.py (same functions from pilot_run.py, same specs
  B_primary / A_no_future_VPD / original, learners linear+lightgbm / elastic_net, h = 1, 2, 4, 8, 12,
  same folds, purge, HAC lag, 0.1 kPa scale, seed), period 1991-01-01..2024-12-31.
- Outcomes: ERA5-Land SM1 and RZSM weekly anomalies on ALL weeks of 1991–2024 (no CCI mask).
- Comparison: the same outcomes on CCI-valid weeks (outcome_source ERA5L_SM1 / ERA5L_RZSM in
  results\tables\cci_dml_E1B.csv).
- Report (B_primary, linear+lightgbm): per lc_class and h, median theta, median standardised effect
  (theta × (SD VPD anom / 0.1) / SD outcome anom on the estimation rows), share negative, for
  all-weeks and CCI-weeks; and the paired per-point difference (all-weeks minus CCI-weeks) of theta
  and of standardised effect: median and IQR. Summaries for the 64 points and for the 61 only.
- Output: results\tables\cci_sample_check.csv (all specs, learners, h; one row per point × outcome ×
  sample × spec × learner × h).

## B) Climate / land-cover model (batch-1, 60 points)
- Outcome: point standardised effect of ERA5-Land RZSM, B_primary, linear+lightgbm, from the batch-1
  E1-B fits (theta from results\tables\batch1_dml_E1B.csv; SD(VPD anom) and SD(RZSM anom) on the
  estimation rows of the same design, period 1958–2024). se_std = se_hac × (SD VPD / 0.1) / SD RZSM.
- Primary horizons h = 2 and h = 4 (pre-specified); all h (1, 2, 4, 8, 12) in a supplementary table.
- Predictors: lc_class (categorical, cropland = reference; forest, grass_shrub), mean VPD, mean P,
  mean RZSM (absolute weekly means over 1958–2024 from the *_weekly_anom.parquet "_abs" columns),
  elevation. Each continuous predictor z-scored across the 60 points (elevation also z-scored, so all
  continuous coefficients are per 1 SD across points).
- Elevation source: ERA5-Land model orography = geopotential / 9.80665 from ECMWF's ERA5-Land
  invariant file geo_1279l4_0.1x0.1.grib2_v4_unpack.nc (confluence.ecmwf.int, attachment 140385202),
  value at each point's 0.1° grid cell.
- Models: (1) lc_class only; (2) lc_class + z mean VPD + z mean P + z mean RZSM + z elevation.
  Each fitted by WLS with weights 1 / se_std² and by unweighted OLS; HC3 standard errors and 95% CIs
  for all. No variable selection, no other model variants.
- Output: results\tables\climate_lc_model.csv (h, model, estimator, term, coef, se_hc3, ci_low,
  ci_high, p_value, n, r2).

No causal interpretation of A or B.
