# F9, version B, script 3: whose badge doesn't work?
#
# Reads doors.log. Each line looks like:
#   2026-12-03 08:15:02 Door=Workshop Badge=1042 Status=refused
# Status is refused or opened. Prints exactly:
#   Refused by badge:
#   <badge> <number of times it was refused>    (one line for each badge that was refused, most first)
#   CALL: badge <badge>                         (for each badge with 8 or more, in the same order)

$badges = foreach ($line in Get-Content -Path doors.log) {
    if ($line -match "Status=refused" -and $line -match "Badge=(\S+)") {
        $Matches[1]
    }
}
$counts = $badges | Group-Object | Sort-Object Count -Descending

Write-Output "Refused by badge:"
foreach ($group in $counts) {
    Write-Output "$($group.Name) $($group.Count)"
}
foreach ($group in $counts) {
    if ($group.Count -ge 8) {
        Write-Output "CALL: badge $($group.Name)"
    }
}
