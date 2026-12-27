-- Members who joined on 2026-01-01 or later, the newest first. Same day? Then by name. Columns: name, joined
SELECT name, joined
FROM members
WHERE joined >= '2026-01-01'
ORDER BY joined DESC, name;
