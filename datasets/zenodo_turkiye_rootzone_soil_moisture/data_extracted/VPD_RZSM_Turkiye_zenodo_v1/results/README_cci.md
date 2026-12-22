# ESA CCI SM check of E1-B (66 points)

Spec: `logs/protocol_deviations.md`, entry of 2026-11-28 (written before any CCI estimate).

## Files
- `tables/cci_dml_E1B.csv` – one row per point × outcome_source (CCI, ERA5L_SM1, ERA5L_RZSM) × spec ×
  learner × h. Columns: point_id, lc_class, stratum, outcome_source, spec, learner, h, theta (m³/m³ per
  0.1 kPa VPD anomaly), se_hac, ci_low, ci_high, p_value, n, oof_r2_outcome, oof_r2_treatment, low_n
  (< 300 valid CCI weeks), sd_vpd, sd_outcome, std_effect (= theta × (SD VPD anom / 0.1) / SD outcome anom).
  All rows are kept, including non-significant ones.
- `tables/cci_coverage.csv` – per point: CCI cell, distance, share of valid days (flag == 0) by decade
  and by season, valid weeks 1991–2024.
- `tables/cci_dml_E1B_skipped.json` – fits not run (too few rows), if any.
- Inputs: `data/processed/cci/<point_id>_cci_daily.parquet`, `data/processed/cci/cci_cells.csv`.

## Interpretation note (read before using the numbers)
- CCI SM COMBINED is rescaled to a land-surface-model climatology (GLDAS-Noah). Its absolute level and
  variance therefore partly reflect that model; anomalies are partly, not purely, observation-driven.
- The satellite signal represents only the top ~2–5 cm of soil, so the closest model comparator is
  ERA5-Land SM1 (0–7 cm), not root-zone soil moisture.
- The treatment, confounders and future forcing all still come from ERA5-Land reanalysis.
- CCI cells (0.25°) are 10–18 km from the ERA5-Land points (0.1°), so the two series do not describe
  exactly the same area.
- CCI days are UTC calendar days; ERA5-Land days are UTC+2 days. The weekly aggregation makes this
  minor but it is not zero.
- Valid CCI observations are missing in frozen/snow periods and over dense vegetation; gaps are not
  filled, so CCI-based estimates use fewer, seasonally uneven weeks. The ERA5-Land comparators are
  computed on exactly the same weeks.
- These are diagnostics of agreement between an observation-based product and the model under the
  same design. They are not, on their own, evidence of a causal effect.
