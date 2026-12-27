-- Who does the most work? Each mechanic's name, number of jobs and total hours, the most hours first.
-- Tables: jobs, mechanics. Columns: name, number of jobs, total hours
SELECT name, COUNT(*), SUM(hours) AS total
FROM jobs
JOIN mechanics ON jobs.mechanic_id = mechanics.id
GROUP BY mechanics.id
ORDER BY total DESC;
