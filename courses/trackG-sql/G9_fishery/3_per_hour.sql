-- How many kilos each boat catches per hour at sea: all its kilos divided by all its hours, rounded to 1 decimal.
-- Only count the trips that sent in a report. The best boat first. Columns: boat name, kilos per hour
-- Step 1 (the WITH part): one row per trip, with its total kilos. Step 2: join that with trips and boats.
WITH per_trip AS (
  SELECT trip_id, SUM(CAST(REPLACE(weight, ',', '') AS REAL)) AS kilos
  FROM catches
  GROUP BY trip_id
)
SELECT boats.name, ROUND(SUM(kilos) / SUM((julianday(returned) - julianday(departed)) * 24), 1) AS per_hour
FROM trips
JOIN per_trip ON per_trip.trip_id = trips.id
JOIN boats ON trips.boat_id = boats.id
GROUP BY boats.id
ORDER BY per_hour DESC;
