<#
Reproduce the full VPD -> soil moisture analysis (pilot, batch 1, ESA CCI check, climate/land-cover model, H6).

Usage (from this folder, Windows PowerShell):
    .\run_all.ps1                 # analysis only, from the data already on disk
    .\run_all.ps1 -Download       # also (re)download ERA5-Land and ESA CCI (resumable; ~hours)
    .\run_all.ps1 -From cci       # start at a later stage: pilot | batch1 | cci | models

Requirements: Python 3.12 (py launcher), packages in env\requirements_freeze.txt
    py -m pip install --user -r env\requirements_freeze.txt
ERA5-Land downloads need a CDS account and %USERPROFILE%\.cdsapirc (not part of this package) and the
ERA5-Land licence accepted on the CDS website. ESA CCI SM (CEDA) and the ERA5-Land orography file are public.

Pre-registrations and deviations: see logs\ (listed in README_REPRO.md). Outputs: results\ (see results\INDEX.md).
#>
param([switch]$Download, [ValidateSet("pilot", "batch1", "cci", "models")][string]$From = "pilot")

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$env:PYTHONIOENCODING = "utf-8"
Set-Location $Root
New-Item -ItemType Directory -Force "$Root\results\tables", "$Root\logs" | Out-Null
$stages = @("pilot", "batch1", "cci", "models")
$start = [array]::IndexOf($stages, $From)

function Invoke-Step([string]$Name, [string[]]$PyArgs, [string]$Log) {
    Write-Host "== $Name" -ForegroundColor Cyan
    $cmd = "py -P -E " + (($PyArgs | ForEach-Object { '"' + $_ + '"' }) -join ' ')
    if ($Log) { cmd /c "$cmd > `"$Log`" 2>&1" } else { cmd /c $cmd }
    if ($LASTEXITCODE -ne 0) { throw "$Name failed (exit $LASTEXITCODE). See $Log" }
}

# ---------- 1. Pilot (6 sites) ----------
if ($start -le 0) {
    if ($Download) {
        Invoke-Step "pilot: download ERA5-Land" @("scripts\pilot_download.py") "$Root\logs\pilot_download_stdout.txt"
    }
    Invoke-Step "pilot: extract ZIPs" @("scripts\pilot_extract.py") "$Root\logs\pilot_extract_stdout.txt"
    Invoke-Step "pilot: hourly parquet" @("scripts\pilot_to_parquet.py") "$Root\logs\pilot_to_parquet_stdout.txt"
    Invoke-Step "pilot: pilot_run (v2)" @("pilot_run.py", $Root) "$Root\results\pilot_run_log_v2.txt"
    Invoke-Step "pilot: future-forcing sensitivity" @("pilot_sens.py", $Root) "$Root\results\pilot_sens_log.txt"
    Invoke-Step "pilot: E1-B" @("pilot_e1b.py", $Root) "$Root\results\pilot_e1b_log.txt"
}

# ---------- 2. Batch 1 (60 pre-registered points) ----------
if ($start -le 1) {
    if ($Download) {
        Invoke-Step "batch1: download + hourly parquet" @("scripts\batch1_download.py", $Root) "$Root\logs\batch1_stdout.txt"
    }
    Invoke-Step "batch1: E1-B" @("scripts\batch1_e1b.py", $Root) "$Root\results\batch1_e1b_log.txt"
}

# ---------- 3. ESA CCI SM check (66 points) ----------
if ($start -le 2) {
    if ($Download) {
        Invoke-Step "cci: download + extract" @("scripts\cci_download.py", $Root) "$Root\logs\cci_stdout.txt"
        Invoke-Step "cci: coastal 3x3 fetch (deviation 2026-11-29)" @("scripts\cci_fetch_coastal.py", $Root) "$Root\logs\cci_coastal_stdout.txt"
        Invoke-Step "cci: choose nearest valid-land cell (deviation)" @("scripts\cci_select_coastal.py", $Root) "$Root\logs\cci_select_coastal_stdout.txt"
    }
    # The merge step keeps the first-run files as *_prereg_run.csv; start from a clean state.
    Remove-Item "$Root\results\tables\cci_dml_E1B_prereg_run.csv", "$Root\results\tables\cci_coverage_prereg_run.csv" -ErrorAction SilentlyContinue
    Invoke-Step "cci: E1-B, all points" @("scripts\cci_e1b.py", $Root) "$Root\results\cci_e1b_log.txt"
    Invoke-Step "cci: E1-B, 5 coastal points" @("scripts\cci_e1b.py", $Root, "CROP_38.6_27.0,FORE_36.2_29.7,FORE_40.8_40.2,FORE_36.3_35.9,GRAS_39.3_26.3", "_coastal5") "$Root\results\cci_e1b_coastal5_log.txt"
    Invoke-Step "cci: merge + 66/61 summaries" @("scripts\cci_merge_summary.py", $Root) "$Root\results\cci_merge_summary_log.txt"
    Invoke-Step "cci: sample check (A)" @("scripts\cci_sample_check.py", $Root) "$Root\results\cci_sample_check_log.txt"
}

# ---------- 4. Cross-point models ----------
if ($start -le 3) {
    $oro = "$Root\data\raw\static\geo_1279l4_0.1x0.1.grib2_v4_unpack.nc"
    if (-not (Test-Path $oro)) {
        New-Item -ItemType Directory -Force (Split-Path $oro) | Out-Null
        Invoke-WebRequest -UseBasicParsing "https://confluence.ecmwf.int/download/attachments/140385202/geo_1279l4_0.1x0.1.grib2_v4_unpack.nc" -OutFile $oro
    }
    Invoke-Step "models: climate / land-cover (B)" @("scripts\climate_lc_model.py", $Root) "$Root\results\climate_lc_model_log.txt"
    Invoke-Step "models: H6 period comparison" @("scripts\h6_periods.py", $Root) "$Root\results\H6_log.txt"
}

Write-Host "== done. Check against env\checksums_results.csv with: .\run_all.ps1 is deterministic given the same package versions." -ForegroundColor Green
