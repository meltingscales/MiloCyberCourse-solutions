-- Successful logins by people who had already left: the DAY of the login is after left_on.
-- logged_at has a time in it (2026-11-20 08:15), left_on doesn't (2026-11-20): cut off the time before you compare.
-- Tables: logins, accounts, staff. Columns: the person's name, logged_at, source
SELECT staff.name, logged_at, source
FROM logins
JOIN accounts ON LOWER(logins.username) = accounts.username
JOIN staff ON accounts.staff_id = staff.id
WHERE result = 'ok' AND SUBSTR(logged_at, 1, 10) > left_on;
