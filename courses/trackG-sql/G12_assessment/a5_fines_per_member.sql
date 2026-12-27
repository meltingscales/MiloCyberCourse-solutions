-- The total of each member's old fines, rounded to 2 decimals. Clean the names first: no spaces around them, all UPPERCASE.
-- Table: old_fines. Columns: the clean name, the total
SELECT UPPER(TRIM(member)) AS who, ROUND(SUM(CAST(REPLACE(REPLACE(amount, '$', ''), ',', '') AS REAL)), 2)
FROM old_fines
GROUP BY who;
