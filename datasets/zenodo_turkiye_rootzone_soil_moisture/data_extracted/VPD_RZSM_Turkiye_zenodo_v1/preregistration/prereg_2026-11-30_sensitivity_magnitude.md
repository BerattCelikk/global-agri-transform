# Pre-specification, 2026-11-30 ~18:05 UTC: sensitivity to unobserved confounding + practical magnitude

Settings exactly as specified by the coordinator on 2026-11-30 18:01:50 UTC (owner's request of 18:01 UTC).
Status: EXPLORATORY / post hoc with respect to the main analyses (all primary results were known).

Disclosure: before this specification arrived, a first variant of both analyses was written up in
logs\posthoc_2026-11-30_sensitivity_and_magnitude.md and run (results seen: results\posthoc_log.txt,
posthoc_sensitivity_CH.csv, posthoc_magnitude_dry_summer.csv). That variant used df = n − p − 1, benchmarks
P_t0 / VPD_lag1 / SM1_lag1 with k = 1, 3, linear+lightgbm only, and a driest-summer sum over the 12 weeks before the
end of August. The settings below were not changed after seeing those results; both variants are kept and reported.

## Part A — Cinelli & Hazlett (2020) sensitivity, scripts\sens_cinelli_hazlett.py
- 60 batch-1 sites, E1-B, spec B_primary, learners linear+lightgbm (primary) and elastic_net (check), h = 2 and 4,
  full period 1958–2024.
- The cross-fitted residuals were not saved, so each fit is recomputed with the same code, folds and seed; θ must
  match batch1_dml_E1B.csv to ≥ 4 significant digits (checked and reported).
- Final-stage regression u_t = θ v_t + e_t. t = θ̂ / SE_HAC (HAC SE as reported); df = n − 1 (approximation: treats
  the cross-fitted residual regression as having one parameter and weeks as independent; the HAC SE partly
  accounts for autocorrelation).
- R²_{Y~D|X} = t² / (t² + df); RV_{q=1} = ½(√(f⁴ + 4f²) − f²), f = |t|/√df;
  RV_{q=1,α=0.05} with f* = f − 1.96/√(df − 1), RV_α = 0 if f* ≤ 0.
- Benchmarks: P_t (precipitation anomaly at week t, design column P_t0) and lag-1 RZSM anomaly (RZSM_lag1).
  Partial R² with D given all other covariates, and with Y given D and all other covariates, by linear
  residualisation (OLS) on the same rows. Bounds for a confounder k = 1, 2, 3 times as strong as the benchmark on
  both sides (sensemakr formulas, k_D = k_Y = k): bias = SE·√(R²_YZ·R²_DZ/(1 − R²_DZ))·√df; adjusted estimate =
  θ − sign(θ)·bias; adjusted SE = SE·√((1 − R²_YZ)/(1 − R²_DZ))·√(df/(df − 1)); adjusted t; flags: sign overturned
  (adjusted estimate crosses zero) and significance overturned (|adjusted t| < 1.96 while |t| ≥ 1.96).
- Outputs: results\tables\sens_ch_sites.csv, results\tables\sens_ch_summary.csv (median and min RV, RV_α by
  h × class × learner; counts overturned by 1×/2×/3× each benchmark), results\figures\figS2_sensitivity.png/.pdf
  (RV_α per site, sorted; h = 2 and h = 4 panels; horizontal lines at the benchmarks' median partial R² with D and
  with Y), web JPEG < 120 KB.

## Part B — Practical magnitude (illustrative), scripts\practical_magnitude.py
- B1: x m³ m⁻³ over 0–100 cm = 1000·x mm. Median h = 2 and h = 4 effects (B_primary, linear+lightgbm) in mm per
  0.1 kPa, in mm per 1 SD of the site's weekly VPD anomaly, and as a fraction of the site's SD of the weekly RZSM
  anomaly.
- B2: A90 = site's 90th percentile (over 1958–2024) of the June–August mean weekly VPD anomaly. Sustained for 13
  weeks; implied end-of-August RZSM anomaly = Σ_{k=1}^{13} θ_k · A90/0.1, θ_k linearly interpolated from θ at
  h = 1, 2, 4, 8, 12 and zero beyond 12 (linear superposition assumed). Per site and median by class, in m³ m⁻³ and
  mm, and as a fraction of the site's interannual SD of the end-of-August RZSM anomaly (last week ending in August).
- B3: driest summer = year with the largest June–August mean VPD anomaly. Implied end-of-August contribution =
  Σ over June–August weeks t with lag h(t) = 1..12 weeks to the last week of August of θ_{h(t)} · VPDanom_t/0.1
  (lag 0 excluded; lags > 12 contribute zero). Compared with the observed end-of-August RZSM anomaly (ratio, mm).
  Most common driest year across sites reported.
- Outputs: results\tables\practical_magnitude_sites.csv, practical_magnitude_summary.csv.

Then: new NUMBERS entries (existing entries unchanged), FIGURES_LOG entry, Drive backup.
