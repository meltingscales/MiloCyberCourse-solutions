-- The usernames with 5 or more failed logins, the most first. Same number? Then A to Z.
-- The usernames were typed by hand, so make them lowercase first. Table: logins. Columns: username in lowercase, failed logins
SELECT LOWER(username) AS who, COUNT(*) AS failures
FROM logins
WHERE result = 'failed'
GROUP BY who
HAVING COUNT(*) >= 5
ORDER BY failures DESC, who;
