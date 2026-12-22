# Post hoc analyses requested by the owner, 2026-11-30 (written before running; exploratory, not pre-registered)

Requested in the project thread on 2026-11-30 18:01 UTC (after all primary results were known). Both use only
existing data (batch-1 weekly anomaly files and batch1_dml_E1B.csv). They are labelled EXPLORATORY in all outputs.

## S1. Sensitivity to unobserved confounding (Cinelli & Hazlett 2020, doi:10.1111/rssb.12348)
- Scope: 60 batch-1 points, RZSM outcome, spec B_primary, h = 2 and 4 (the primary horizons).
- Robustness values from the DML estimate of each point (linear+lightgbm, as reported): t = theta / se_hac,
  dof = n − p − 1 (n rows, p = number of columns of X in the design), f = |t| / sqrt(dof);
  RV(q=1) = ½(√(f⁴ + 4f²) − f²); RV(q=1, α=0.05) with f* = f − t*_{0.975, dof−1} / sqrt(dof − 1) (0 if f* ≤ 0).
  Partial R² of the treatment with the outcome: R²_{Y~D|X} = t² / (t² + dof).
- Benchmarking (sensemakr formulas, linear analogue): on the same design matrix, OLS of D on X and of Y on (D, X)
  give the partial R² of an observed covariate X_j with D (given the rest) and with Y (given D and the rest).
  Benchmarks: (a) P_t0 (precipitation anomaly in week t), (b) VPD_lag1, (c) SM1_lag1. For k = 1 and k = 3
  ("an unobserved confounder 1× / 3× as strong as X_j", k_D = k_Y = k) the bias bound on the DML estimate is
  |bias| = se_hac · sqrt(R²_YZ · R²_DZ / (1 − R²_DZ)) · sqrt(dof), and the bound-adjusted estimate
  = |theta| − |bias| (in the direction of zero). Reported: share of points whose adjusted estimate stays negative
  (sign unchanged), median RV, median R²_{Y~D|X}, per land-cover class and overall.
- Caveats stated in output: formulas are exact for linear regression and an approximation for DML with
  boosted nuisance models; dof treats weeks as independent (HAC SE partly compensates).

## S2. Practical magnitude: cumulative effect in a dry summer
- Per point: response function theta_p(k), k = 1..12 weeks, by linear interpolation of the point's B_primary
  linear+lightgbm estimates at h = 1, 2, 4, 8, 12 (per 0.1 kPa).
- Dry summer = the year 1958–2024 with the highest mean weekly VPD anomaly over June–August at that point.
  T = last week ending in August of that year.
- VPD-attributable RZSM change at T: C_p = Σ_{k=1..12} theta_p(k) · (VPDanom_{T−k} / 0.1). Under definition B each
  theta(k) is the effect of a one-week pulse holding later forcing fixed, so contributions add under linearity
  (assumption stated).
- Reported per class and overall (median, IQR): mean JJA VPD anomaly of the dry summer (kPa), C_p in m³ m⁻³ and as
  water depth over the 0–100 cm root zone (mm = C_p × 1000), the observed ERA5-Land RZSM anomaly at T, the ratio
  C_p / observed anomaly, and C_p relative to the point's RZSM anomaly SD.
- Also a simple per-week translation: median theta(h=2) × site SD of weekly VPD anomaly, in m³ m⁻³ and mm.
- Uncertainty: medians/IQR across points only (no propagation of per-point SE); stated as a limitation.

Outputs: results\tables\posthoc_sensitivity_CH.csv, results\tables\posthoc_magnitude_dry_summer.csv,
results\posthoc_log.txt; nothing else is changed.
