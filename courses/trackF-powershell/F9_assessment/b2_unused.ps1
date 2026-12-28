# F9, version B, script 2: which accounts does nobody use?
#
# Reads accounts.csv (columns: account, department, days_since_login, is_admin, mailbox_mb).
# An account is unused if days_since_login is 90 or more.
# 1. Write unused.csv with only the unused accounts, and the columns account, is_admin, days_since_login (in that order),
#    sorted by days_since_login, biggest first.
# 2. Print one line for each department that has unused accounts, sorted by the name of the department:
#      <department>: <number of unused accounts> unused, <their mailbox_mb added up> MB
# 3. Print:   <number of unused accounts> of <number of all accounts> are unused

$accounts = Import-Csv -Path accounts.csv
$unused = $accounts | Where-Object { [int]$_.days_since_login -ge 90 } | Sort-Object { [int]$_.days_since_login } -Descending

$unused | Select-Object account, is_admin, days_since_login | Export-Csv -Path unused.csv -NoTypeInformation

$unused | Group-Object -Property department | Sort-Object Name | ForEach-Object {
    $size = ($_.Group | Measure-Object -Property mailbox_mb -Sum).Sum
    "$($_.Name): $($_.Count) unused, $size MB"
}
Write-Output "$(@($unused).Count) of $(@($accounts).Count) are unused"
