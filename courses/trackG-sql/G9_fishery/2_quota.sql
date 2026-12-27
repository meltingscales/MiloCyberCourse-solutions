-- How much of its quota is used up, for EVERY species, also one that nobody caught (that's 0, not NULL).
-- The highest percentage first. Tables: species, catches.
-- Columns: species name, the percentage of quota_kg that was caught, rounded to 1 decimal
SELECT species.name, ROUND(100 * COALESCE(SUM(CAST(REPLACE(weight, ',', '') AS REAL)), 0) / quota_kg, 1) AS used
FROM species
LEFT JOIN catches ON catches.species_id = species.id
GROUP BY species.id
ORDER BY used DESC;
