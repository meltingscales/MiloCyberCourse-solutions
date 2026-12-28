# F9, version A, script 3: who keeps knocking on the VPN?
#
# Reads vpn.log. Each line looks like:
#   2026-12-03 08:15:02 Result=denied User=jsmith From=203.0.113.7
# Result is denied or allowed. Prints exactly:
#   Denied by address:
#   <address> <number of denied attempts>    (one line for each address with denied attempts, most first)
#   BLOCK: <address>                         (for each address with 8 or more, in the same order)

$addresses = foreach ($line in Get-Content -Path vpn.log) {
    if ($line -match "Result=denied" -and $line -match "From=(\S+)") {
        $Matches[1]
    }
}
$counts = $addresses | Group-Object | Sort-Object Count -Descending

Write-Output "Denied by address:"
foreach ($group in $counts) {
    Write-Output "$($group.Name) $($group.Count)"
}
foreach ($group in $counts) {
    if ($group.Count -ge 8) {
        Write-Output "BLOCK: $($group.Name)"
    }
}
