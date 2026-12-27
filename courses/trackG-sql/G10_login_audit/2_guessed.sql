-- Did somebody guess a password? Find each successful login that had 5 or more failed logins of the same username
-- in the hour before it. Table: logins, twice: once as good, once as bad.
-- Columns: the good login's id, its logged_at, its source, the number of failed logins in that hour
SELECT good.id, good.logged_at, good.source, COUNT(*)
FROM logins AS good
JOIN logins AS bad ON LOWER(bad.username) = LOWER(good.username)
WHERE good.result = 'ok'
  AND bad.result = 'failed'
  AND bad.logged_at < good.logged_at
  AND (julianday(good.logged_at) - julianday(bad.logged_at)) * 24 < 1
GROUP BY good.id
HAVING COUNT(*) >= 5;
