-- How many times members from each city borrowed a book. Columns: city, the number of loans
SELECT city, COUNT(*)
FROM loans
JOIN members ON loans.member_id = members.id
GROUP BY city;
