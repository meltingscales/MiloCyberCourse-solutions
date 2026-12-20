# F2: the three biggest files in the folder "files" (inside the current folder).
#
# Prints exactly:
#   Biggest files:
#   <name> <size in bytes>        (three lines, biggest first)
#   <count> files, <total size> bytes in total

Write-Output "Biggest files:"
Get-ChildItem -Path files -File |
    Sort-Object Length -Descending |
    Select-Object -First 3 |
    ForEach-Object { "$($_.Name) $($_.Length)" }

$stats = Get-ChildItem -Path files -File | Measure-Object -Property Length -Sum
Write-Output "$($stats.Count) files, $($stats.Sum) bytes in total"
