# F5: a summary spreadsheet of the helpdesk tickets.
#
# Reads tickets.csv (columns: id, team, priority, hours).
# Writes summary.csv with one row per team, sorted by team name, and the columns:
#   team            the team's name
#   tickets         how many tickets the team has
#   total_hours     the team's hours added up
#   high_priority   how many of the team's tickets have priority "high"
# Writes the same table as a web page, summary.html.
# Then prints exactly one line:
#   Wrote summary.csv and summary.html: <number of teams> teams, <number of tickets> tickets

$tickets = Import-Csv -Path tickets.csv

$summary = $tickets | Group-Object -Property team | Sort-Object Name | ForEach-Object {
    [pscustomobject]@{
        team          = $_.Name
        tickets       = $_.Count
        total_hours   = ($_.Group | Measure-Object -Property hours -Sum).Sum
        high_priority = @($_.Group | Where-Object { $_.priority -eq "high" }).Count
    }
}

$summary | Export-Csv -Path summary.csv -NoTypeInformation
$summary | ConvertTo-Html -Title "Helpdesk summary" | Set-Content -Path summary.html

Write-Output "Wrote summary.csv and summary.html: $(@($summary).Count) teams, $(@($tickets).Count) tickets"
