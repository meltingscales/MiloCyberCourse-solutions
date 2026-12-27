-- The total of all old fines with the word lost anywhere in the note, rounded to 2 decimals. Table: old_fines. One column: the total
SELECT ROUND(SUM(CAST(REPLACE(REPLACE(amount, '$', ''), ',', '') AS REAL)), 2)
FROM old_fines
WHERE note LIKE '%lost%';
