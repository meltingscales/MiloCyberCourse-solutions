-- The genres with more than 3 books. Columns: genre, the number of books
SELECT genre, COUNT(*)
FROM books
GROUP BY genre
HAVING COUNT(*) > 3;
