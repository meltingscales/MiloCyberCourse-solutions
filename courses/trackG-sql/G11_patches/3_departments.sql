-- Which department is the most at risk? For EVERY department: its number of computers, its number of missing critical patches,
-- and the missing patches per computer, rounded to 1 decimal. The highest per computer first.
-- Step 1 (the WITH part) is your first query, with the computer's id. Watch out: whole number / whole number stays whole.
WITH missing AS (
  SELECT computers.id AS computer_id
  FROM computers
  CROSS JOIN patches
  LEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id
  WHERE LOWER(severity) = 'critical' AND installed.patch_id IS NULL
)
SELECT department, COUNT(DISTINCT computers.id), COUNT(missing.computer_id),
       ROUND(1.0 * COUNT(missing.computer_id) / COUNT(DISTINCT computers.id), 1) AS per_computer
FROM computers
LEFT JOIN missing ON missing.computer_id = computers.id
GROUP BY department
ORDER BY per_computer DESC;
