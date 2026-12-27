-- The books that nobody ever borrowed. Column: title
SELECT title
FROM books
LEFT JOIN loans ON loans.book_id = books.id
WHERE loans.id IS NULL;
