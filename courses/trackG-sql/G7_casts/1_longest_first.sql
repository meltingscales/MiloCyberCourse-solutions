-- The old tickets, most hours first, sorted as NUMBERS. Same hours? Then the lowest id first.
-- Table: old_tickets. Columns: id, the hours as a number
SELECT id, CAST(hours AS REAL) AS hours_number
FROM old_tickets
ORDER BY hours_number DESC, id;
