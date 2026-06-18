$procs = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine -match 'web_app.py' }
if ($procs) {
    foreach ($p in $procs) {
        Write-Output "Killing PID $($p.ProcessId) -> $($p.CommandLine)"
        try { Stop-Process -Id $p.ProcessId -Force -ErrorAction Stop } catch { Write-Output "Failed to kill $($p.ProcessId): $_" }
    }
} else {
    Write-Output 'No web_app.py processes found'
}
Write-Output 'Done'
