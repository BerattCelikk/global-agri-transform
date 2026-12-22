param([int]$Year, [string]$Root)
# Waits until the CCI download log shows YEAR >= $Year, or END, or the process is gone. Prints a summary.
$log = Join-Path $Root "logs\cci_download.log"
while ($true) {
    $lines = if (Test-Path $log) { Get-Content $log } else { @() }
    $years = $lines | Where-Object { $_ -match "`tYEAR`t(\d{4})" } | ForEach-Object { [int]($_ -replace '.*\tYEAR\t(\d{4}).*', '$1') }
    $last = ($years | Measure-Object -Maximum).Maximum
    $fails = ($lines | Where-Object { $_ -match "`tFAIL`t" }).Count
    $ended = [bool]($lines | Where-Object { $_ -match "`tEND`t" })
    $alive = [bool](Get-Process -Name python, py -ErrorAction SilentlyContinue | Where-Object { $_.Path -like '*Python*' })
    if ($last -ge $Year -or $ended) { "last_year=$last file_failures=$fails ended=$ended"; break }
    if (-not $alive) { "PROCESS GONE last_year=$last file_failures=$fails"; break }
    Start-Sleep 120
}
