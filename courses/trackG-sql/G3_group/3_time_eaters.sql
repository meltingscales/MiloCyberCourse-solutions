-- The categories that took MORE than 10 hours in total. Table: tickets. Columns: category, total hours
-- Write the whole query yourself.
SELECT category, SUM(hours) AS total
FROM tickets
GROUP BY category
HAVING SUM(hours) > 10;
