-- Addresses that failed to log in on 3 or more DIFFERENT usernames. Capitals don't make a username different.
-- The most usernames first. Table: logins. Columns: source, the number of different usernames
SELECT source, COUNT(DISTINCT LOWER(username)) AS names
FROM logins
WHERE result = 'failed'
GROUP BY source
HAVING COUNT(DISTINCT LOWER(username)) >= 3
ORDER BY names DESC;
