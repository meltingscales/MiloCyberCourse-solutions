-- How many times books of each genre were borrowed. Columns: genre, the number of loans
SELECT genre, COUNT(*)
FROM loans
JOIN books ON loans.book_id = books.id
GROUP BY genre;
