# VPD → soil moisture, Türkiye: reproducibility package

Built 2026-11-30. Everything needed to rerun the analysis from the data on disk, and to check that the
outputs are identical.

## Run
```powershell
py -m pip install --user -r env\requirements_freeze.txt
.\run_all.ps1                 # analysis from the data already on disk
.\run_all.ps1 -Download       # also re-download ERA5-Land + ESA CCI (hours; resumable)
.\run_all.ps1 -From models    # only the cross-point models (climate/land cover, H6)
```
Python 3.12.10 (env\python_version.txt). All fits use seed 20261128 and are deterministic: rerunning
scripts\climate_lc_model.py on 2026-11-30 reproduced results\tables\climate_lc_model.csv byte for byte.
Full runtime without downloads: roughly 3–4 hours on this PC (most of it the CCI and H6 fits).

## Data sources
- ERA5-Land point time series, CDS dataset `reanalysis-era5-land-timeseries`, 13 variables, 1958–2024.
  Needs a CDS account, `%USERPROFILE%\.cdsapirc` (NOT included) and the ERA5-Land licence accepted on CDS.
- ESA CCI SM COMBINED v09.2 daily, CEDA open archive (public; cite the CEDA catalogue record
  https://catalogue.ceda.ac.uk/uuid/d4e66299f5054129b8076fb7502949e1; terms: ESA CCI SM T&Cs).
- ERA5-Land orography (geopotential), ECMWF file geo_1279l4_0.1x0.1.grib2_v4_unpack.nc (public).
- Point list: data\points_batch1.csv (60 pre-registered points); pilot sites in scripts\pilot_download.py.

## Pipeline (in run order)
| Step | Script | Output |
|---|---|---|
| pilot download / extract / parquet | scripts\pilot_download.py, pilot_extract.py, pilot_to_parquet.py | data\raw\pilot, data\processed\pilot |
| pilot analysis | pilot_run.py, pilot_sens.py, pilot_e1b.py (project root) | results\tables\pilot_* |
| batch-1 download + parquet | scripts\batch1_download.py | data\raw\batch1, data\processed\batch1 |
| batch-1 E1-B | scripts\batch1_e1b.py | results\tables\batch1_dml_E1B.csv |
| CCI download / coastal fetch / cell choice | scripts\cci_download.py, cci_fetch_coastal.py, cci_select_coastal.py | data\processed\cci |
| CCI E1-B + merge | scripts\cci_e1b.py, cci_merge_summary.py | results\tables\cci_* |
| CCI sample check | scripts\cci_sample_check.py | results\tables\cci_sample_check.csv |
| climate / land-cover model | scripts\climate_lc_model.py | results\tables\climate_lc_model*.csv |
| H6 period comparison | scripts\h6_periods.py | results\tables\H6_* |

Shared functions (VPD, daily/weekly aggregation, climatology, DML, folds, HAC, learners) live in
pilot_run.py above the line `SEED = 20261128`; all later scripts import them from there.
Table-by-table map: results\INDEX.md.

## Pre-registrations and deviations (logs\)
- protocol_deviations.md — 2026-11-28 CCI validation spec (pre-registered) + 2026-11-29 observation (5 sea cells).
- protocol_deviation_2026-11-29.md — owner-approved deviation: nearest valid-land CCI cell for 5 coastal points.
- prereg_2026-11-29_climate_lc_and_cci_sample.md — (A) CCI sample check, (B) climate/land-cover model.
- prereg_2026-11-30_H6.md — H6 period comparison.
- Earlier specs (pilot, E1 definition B, 60-point list) were given as coordinator briefs on 2026-11-28; the
  batch-1 list is fixed in data\points_batch1.csv.
- Known code fixes, none of which changed settings: pilot accumulation check limited to tp/ssrd (sf all-zero
  at Harran, 2026-11-28); H6 FDR step fixed (duplicate index) and summary regenerated from the saved fits
  (`--summary-only`), 2026-11-30.

## Integrity
- env\checksums_inputs.csv — SHA256 of the point list, raw ZIPs/NetCDFs, CCI extracts, all processed files.
- env\checksums_results.csv — SHA256 of every results table as delivered on 2026-11-30.
- env\requirements_freeze.txt — exact package versions (user site-packages).

## Not included
The CDS key, the deleted global CCI daily files (re-downloadable), and any manuscript text.
