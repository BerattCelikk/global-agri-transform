# Protocol log and deviations

## 2026-11-28 — CCI SM validation spec, pre-registered, no CCI estimates seen

Written before any ESA CCI soil-moisture value was extracted or any CCI-based estimate was computed.
These settings are fixed and will not be changed after seeing CCI results.

**Data**
- Product: ESA CCI SM COMBINED, daily, 0.25°, version v09.2 (latest version folder on the CEDA open
  archive: https://dap.ceda.ac.uk/neodc/esacci/soil_moisture/data/daily_files/COMBINED/v09.2/).
  Coverage on the archive: 1978-11-01 to 2024-12-31. Public data; no login or licence acceptance step.
  Use is covered by the ESA CCI SM terms (citation of the catalogue record required).
- All daily global files 1978-11-01..2024-12-31 are downloaded (≈1.07 MB each, ≈16,860 files, ≈18 GB),
  3 parallel downloads, 3 retries with backoff, checkpoint/resume by year, log logs\cci_download.log.
  Each global file is deleted after the 66 point cells are extracted.
- Points: the 60 batch-1 points (data\points_batch1.csv) + the 6 pilot sites. For pilot sites the
  ERA5-Land grid coordinates actually returned by CDS are used (pilot_qc_report.json), since the
  forcing comes from that cell. Each point is matched to the nearest 0.25° CCI cell centre; the cell
  centre and the distance (degrees and km) are logged.
- Extracted per point and day: sm, flag, sm_uncertainty, dnflag, mode, sensor.
- Clarification added after a 1978 test extraction (61 days; no CCI estimates computed): ERA5-Land
  points on x.0/x.5 lie exactly between two CCI cell centres. Tie rule = first index in file order
  (numpy argmin), i.e. the northern cell for latitude ties and the western cell for longitude ties.
  Resulting distances 10–18 km; all 66 points map to 66 distinct CCI cells (data\processed\cci\cci_cells.csv).

**Quality**
- An observation is valid only if flag == 0 (no flag bit set) and sm is finite. No gap filling.
- Coverage reported per point: share of valid days by decade and by season (DJF/MAM/JJA/SON).

**Weekly series and anomalies**
- CCI daily anomalies vs a 1991–2020 day-of-year climatology of the valid daily values (365-day
  calendar, Feb 29 merged with Feb 28 as in the ERA5-Land pipeline), 31-day circular smoothing
  (doy_climatology from pilot_run.py).
- Weekly W-SUN mean of the valid daily anomalies when ≥3 valid days in the week, else NaN.
- Analysis period 1991-01-01 to 2024-12-31 (last full year).
- ERA5-Land forcing anomalies and comparator outcomes unchanged from batch 1 / pilot
  (1981–2010 reference, weekly mean with ≥6 days).

**Estimation (E1-B, same code as scripts\batch1_e1b.py / pilot_e1b.py)**
- Outcome: CCI SM weekly anomaly at t+h. Treatment: ERA5-Land VPD anomaly at t. Confounders, lags
  (4 weeks of P, SSRD, WS, VPD, SM1, RZSM) and week-by-week future P, SSRD, WS, VPD from ERA5-Land
  exactly as before. h = 1, 2, 4, 8, 12. Specs B_primary, A_no_future_VPD, original. Learners
  linear+lightgbm and elastic_net. Same blocked purged folds (5 blocks, purge h+4+4), HAC lag h+4,
  scale 0.1 kPa, seed 20261128.
- The weekly frame is restricted to 1991-01-01..2024-12-31 before the design is built; rows with NaN
  outcome are dropped and n is recorded.
- Comparators on the SAME weeks: outcome = ERA5-Land SM1 (0–7 cm) anomaly and RZSM anomaly, each set
  to NaN wherever the CCI weekly outcome is NaN, so all three outcomes use identical rows.
- Points with < 300 valid CCI weeks in 1991–2024 are estimated but flagged low_n.
- Standardised effect = theta × (SD(VPD anom) / 0.1) / SD(outcome anom), SDs taken on the estimation
  rows of each fit (theta is per 0.1 kPa).

**Outputs**
- results\tables\cci_dml_E1B.csv (point_id, lc_class, stratum, outcome_source [CCI|ERA5L_SM1|ERA5L_RZSM],
  spec, learner, h, theta, se_hac, ci_low, ci_high, p_value, n, oof_r2_outcome, oof_r2_treatment,
  low_n, sd_vpd, sd_outcome, std_effect). All rows kept, including non-significant ones.
- results\tables\cci_coverage.csv; results\README_cci.md with the interpretation note.

## 2026-11-29 — Observation after the CCI run (no change made)

The tie rule above mapped 5 coastal points to CCI cells with no valid data on any day (sm and flag
NaN throughout, i.e. not a land cell in the product): CROP_38.6_27.0 (38.625, 26.875), FORE_36.2_29.7
(36.125, 29.625), FORE_40.8_40.2 (40.875, 40.125), FORE_36.3_35.9 (36.375, 35.875), GRAS_39.3_26.3
(39.375, 26.375). They are flagged low_n with 0 valid weeks and have no CCI-based estimates; the CCI
analysis uses the other 61 points. The protocol was not changed. Any re-mapping of these 5 points
(e.g. nearest land cell) would be a separate, documented deviation decided by the project owner.
