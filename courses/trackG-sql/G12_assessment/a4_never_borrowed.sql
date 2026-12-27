-- The members who never borrowed a book. Column: name
SELECT name
FROM members
LEFT JOIN loans ON loans.member_id = members.id
WHERE loans.id IS NULL;
