-- Customers complain about waiting. For each kind of job: the average number of hours from drop-off to pick-up,
-- rounded to 1 decimal, the longest wait first. Leave out cars that are still in the shop.
-- Table: jobs. Columns: kind, average wait
SELECT kind, ROUND(AVG((julianday(picked_up) - julianday(dropped_off)) * 24), 1) AS wait
FROM jobs
WHERE picked_up IS NOT NULL
GROUP BY kind
ORDER BY wait DESC;
