-- Critical patches have to be installed within 14 days after their release. Pretend that today is 2026-12-01.
-- Which missing ones are overdue, and by how many days? (Released 20 days ago is 6 days overdue.)
-- The longest overdue first. Same number? Then by computer, then by patch. Columns: the computer's name, the patch's name, days overdue
SELECT computers.name, patches.name, julianday('2026-12-01') - julianday(released) - 14 AS overdue
FROM computers
CROSS JOIN patches
LEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id
WHERE LOWER(severity) = 'critical'
  AND installed.patch_id IS NULL
  AND julianday('2026-12-01') - julianday(released) > 14
ORDER BY overdue DESC, computers.name, patches.name;
