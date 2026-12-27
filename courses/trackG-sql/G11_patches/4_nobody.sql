-- Computers that nobody owns AND that miss at least one critical patch: nobody will fix these by themselves.
-- The most missing patches first. Same number? Then by name. Columns: the computer's name, the number of missing critical patches
SELECT computers.name, COUNT(*) AS missing
FROM computers
CROSS JOIN patches
LEFT JOIN installed ON installed.computer_id = computers.id AND installed.patch_id = patches.id
WHERE owner IS NULL AND LOWER(severity) = 'critical' AND installed.patch_id IS NULL
GROUP BY computers.id
ORDER BY missing DESC, computers.name;
