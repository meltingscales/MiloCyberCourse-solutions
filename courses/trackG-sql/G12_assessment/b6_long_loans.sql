-- The loans that took more than 21 days, the longest first. Same number of days? Then the lowest id first. Only loans that came back.
-- Columns: the loan's id, the number of days
SELECT id, julianday(returned) - julianday(borrowed) AS days
FROM loans
WHERE julianday(returned) - julianday(borrowed) > 21
ORDER BY days DESC, id;
