# F9, version A, script 2: who has to bring something back?
#
# Reads loans.csv (columns: device, borrower, department, days_out, value).
# A device is overdue if days_out is more than 30.
# 1. Write overdue.csv with only the overdue devices, and the columns borrower, device, days_out (in that order),
#    sorted by days_out, biggest first.
# 2. Print one line for each department that has overdue devices, sorted by the name of the department:
#      <department>: <number of overdue devices> overdue, worth <their value added up>
# 3. Print:   <number of overdue devices> of <number of all devices> are overdue

$loans = Import-Csv -Path loans.csv
$overdue = $loans | Where-Object { [int]$_.days_out -gt 30 } | Sort-Object { [int]$_.days_out } -Descending

$overdue | Select-Object borrower, device, days_out | Export-Csv -Path overdue.csv -NoTypeInformation

$overdue | Group-Object -Property department | Sort-Object Name | ForEach-Object {
    $worth = ($_.Group | Measure-Object -Property value -Sum).Sum
    "$($_.Name): $($_.Count) overdue, worth $worth"
}
Write-Output "$(@($overdue).Count) of $(@($loans).Count) are overdue"
