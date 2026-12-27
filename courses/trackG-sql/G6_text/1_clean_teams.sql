-- The number of old tickets per team. The team names are messy: remove the spaces around them and make them UPPERCASE first.
-- Table: old_tickets. Columns: the clean team, the number of tickets
SELECT UPPER(TRIM(team)) AS clean_team, COUNT(*)
FROM old_tickets
GROUP BY clean_team;
