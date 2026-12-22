param([int]$TargetPid)
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[W.P]::SetThreadExecutionState([uint32]"0x80000001") | Out-Null
while (Get-Process -Id $TargetPid -ErrorAction SilentlyContinue) { Start-Sleep 60 }
[W.P]::SetThreadExecutionState([uint32]"0x80000000") | Out-Null
