-- Does each job make money? Profit = the price, minus the hours times the mechanic's hourly_cost, minus the cost of all its parts.
-- The worst job first. Some jobs use no parts: they must be in the list too.
-- Tables: jobs, mechanics, parts. Columns: the job's id, kind, profit
SELECT jobs.id, kind,
       price - jobs.hours * hourly_cost - COALESCE(SUM(parts.cost), 0) AS profit
FROM jobs
JOIN mechanics ON jobs.mechanic_id = mechanics.id
LEFT JOIN parts ON parts.job_id = jobs.id
GROUP BY jobs.id
ORDER BY profit;
