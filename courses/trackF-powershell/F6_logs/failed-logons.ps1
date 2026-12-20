# F6: who is failing to log on?
#
# Reads security.log. Each line looks like:
#   2026-12-01 08:15:02 EventID=4625 Account=jsmith Source=10.0.0.15
# EventID=4625 means a FAILED logon (4624 is a successful one).
# Prints exactly:
#   Failed logons by account:
#   <account> <number of failed logons>      (one line per account with failures, most failures first)
#   ALERT: <account> had <number> failed logons    (for each account with 5 or more, in the same order)

$accounts = foreach ($line in Get-Content -Path security.log) {
    if ($line -match "EventID=4625" -and $line -match "Account=(\S+)") {
        $Matches[1]
    }
}

$counts = $accounts | Group-Object | Sort-Object Count -Descending

Write-Output "Failed logons by account:"
foreach ($group in $counts) {
    Write-Output "$($group.Name) $($group.Count)"
}
foreach ($group in $counts) {
    if ($group.Count -ge 5) {
        Write-Output "ALERT: $($group.Name) had $($group.Count) failed logons"
    }
}
