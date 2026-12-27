-- The total cost of all old tickets. The costs look like $1,250.00: remove the $ and the comma, then turn them into numbers.
-- Table: old_tickets. One column: the total, rounded to 2 decimals
SELECT ROUND(SUM(CAST(REPLACE(REPLACE(cost, '$', ''), ',', '') AS REAL)), 2) AS total
FROM old_tickets;
