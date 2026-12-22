# Results index

Which table comes from which script, under which pre-registration. "Primary" = the pre-specified main
analysis of that protocol; everything else is secondary/supplementary or diagnostic. Units: theta in m³/m³
per 0.1 kPa VPD anomaly; standardised effect = SD of outcome anomaly per SD of VPD anomaly.

| Table (results\tables\) | Script | Protocol / log | Status |
|---|---|---|---|
| pilot_inventory.csv, pilot_vpd_qc.csv, pilot_descriptives.csv | pilot_run.py (v2) | coordinator brief 2026-11-28; accumulation-check fix (sf excluded) noted in results\pilot_run_log_v2.txt | pilot diagnostics |
| pilot_pcmciplus_links.csv | pilot_run.py | as above | pilot diagnostics |
| pilot_dml_theta.csv, pilot_contrast.json | pilot_run.py | as above (original design) | pilot diagnostics |
| pilot_dml_sensitivity_future_forcing.csv | pilot_sens.py | exploratory, not pre-registered | exploratory |
| pilot_dml_E1B.csv | pilot_e1b.py | E1 definition B (2026-11-28) | pilot diagnostics |
| batch1_dml_E1B.csv | scripts\batch1_e1b.py | pre-registered 60-point list (data\points_batch1.csv); E1-B | **primary: spec B_primary, learner linear+lightgbm**; other specs/learners/h secondary |
| cci_coverage.csv | scripts\cci_e1b.py + cci_merge_summary.py | logs\protocol_deviations.md (2026-11-28 CCI spec) + logs\protocol_deviation_2026-11-29.md | descriptive |
| cci_dml_E1B.csv | scripts\cci_e1b.py + cci_merge_summary.py | as above; column cell_rule / deviation_point marks the 3 deviation points | CCI check; B_primary + linear+lightgbm reported first |
| cci_dml_E1B_prereg_run.csv, cci_coverage_prereg_run.csv | scripts\cci_e1b.py (first run) | 2026-11-28 CCI spec, before the deviation | kept unchanged for audit |
| cci_dml_E1B_coastal5.csv, cci_coverage_coastal5.csv | scripts\cci_e1b.py (5 points) | logs\protocol_deviation_2026-11-29.md | deviation run |
| cci_sample_check.csv | scripts\cci_sample_check.py | logs\prereg_2026-11-29_climate_lc_and_cci_sample.md (A) | pre-registered check |
| climate_lc_model.csv, climate_lc_model_inputs.csv | scripts\climate_lc_model.py | logs\prereg_2026-11-29_climate_lc_and_cci_sample.md (B) | **primary: h = 2, 4**; other h supplementary |
| H6_period_dml.csv, H6_point_deltas.csv, H6_summary.csv, H6_vpd_change.csv | scripts\h6_periods.py | logs\prereg_2026-11-30_H6.md | **primary: RZSM, B_primary, linear+lightgbm, h = 2, 4, BH-FDR over 24 tests**; rest supplementary |

| results\diagnostics\synthetic_future_forcing_v2_summary.csv | not produced here: copied from coordinator project on 2026-11-30 (SHA256 2f523bb9f3c26d24914a0b66f9b16cb9c492ec29fda90f5761bc1a543b6821eb); generator notebooks/S2_future_forcing_synthetic.py lives in the coordinator project zip | E1 definition B decision (2026-11-28) | synthetic benchmark (12 replications) |
| results\NUMBERS.md, results\NUMBERS.csv | scripts\make_numbers.py (reads the tables above; no estimation) | all of the above | reference list |

Logs with printed summaries: results\*_log*.txt. Interpretation notes for the CCI check: results\README_cci.md.
Not part of the pre-registered analyses: scripts\explore_std_effect.py (ad-hoc standardised-effect
description used in a chat explanation on 2026-11-28).
