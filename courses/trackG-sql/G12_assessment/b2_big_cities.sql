-- The cities with more than 3 members. Columns: city, the number of members
SELECT city, COUNT(*)
FROM members
GROUP BY city
HAVING COUNT(*) > 3;
