-- Books with more than 300 pages, the longest first. Same length? Then by title. Columns: title, pages
SELECT title, pages
FROM books
WHERE pages > 300
ORDER BY pages DESC, title;
