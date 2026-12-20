# F4: which computers need attention?
#
# Reads assets.csv (columns: computer, owner, os, days_since_patch, disk_free_gb).
# A computer needs attention if days_since_patch is more than 30, OR disk_free_gb is less than 20.
# Writes needs_attention.csv with the columns computer, owner, days_since_patch, disk_free_gb (in that order),
# sorted by days_since_patch, biggest first. Then prints exactly one line:
#   <number that need attention> of <number of computers> computers need attention

$computers = Import-Csv -Path assets.csv

$attention = $computers |
    Where-Object { [int]$_.days_since_patch -gt 30 -or [int]$_.disk_free_gb -lt 20 } |
    Sort-Object { [int]$_.days_since_patch } -Descending

$attention |
    Select-Object computer, owner, days_since_patch, disk_free_gb |
    Export-Csv -Path needs_attention.csv -NoTypeInformation

Write-Output "$(@($attention).Count) of $(@($computers).Count) computers need attention"
