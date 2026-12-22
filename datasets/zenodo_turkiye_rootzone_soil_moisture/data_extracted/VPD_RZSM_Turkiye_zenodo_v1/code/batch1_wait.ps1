param([int]$Target, [string]$Root)
# Waits until at least $Target points are finished (ok or failed) in logs\batch1_status.json,
# or the batch has ended. Prints a one-line summary.
$status = Join-Path $Root "logs\batch1_status.json"
$log = Join-Path $Root "logs\batch1_download.log"
while ($true) {
    $n = 0; $ok = 0; $bad = @()
    if (Test-Path $status) {
        try {
            $j = Get-Content $status -Raw | ConvertFrom-Json
            foreach ($p in $j.PSObject.Properties) { $n++; if ($p.Value.status -eq 'ok') { $ok++ } else { $bad += $p.Name } }
        } catch {}
    }
    $ended = (Test-Path $log) -and (Select-String -Path $log -Pattern 'status=batch_end' -Quiet)
    if ($n -ge $Target -or $ended) {
        "finished=$n ok=$ok failed=$($bad.Count) ended=$ended failed_ids=$($bad -join ',')"
        break
    }
    Start-Sleep 60
}
