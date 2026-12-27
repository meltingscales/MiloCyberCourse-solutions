-- How many days books of each genre stay away on average, rounded to 1 decimal, the longest first. Only loans that came back.
-- Columns: genre, the average number of days
SELECT genre, ROUND(AVG(julianday(returned) - julianday(borrowed)), 1) AS days
FROM loans
JOIN books ON loans.book_id = books.id
WHERE returned IS NOT NULL
GROUP BY genre
ORDER BY days DESC;
