-- The yield table: how many kilos of each species were caught in each season. The weights are text, like '1,250 kg'.
-- Sort by species, then season, A to Z. Tables: catches, trips, species. Columns: species name, season, kilos
SELECT species.name, season, SUM(CAST(REPLACE(weight, ',', '') AS REAL)) AS kilos
FROM catches
JOIN trips ON catches.trip_id = trips.id
JOIN species ON catches.species_id = species.id
GROUP BY species.name, season
ORDER BY species.name, season;
