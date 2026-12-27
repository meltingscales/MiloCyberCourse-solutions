-- The trips that didn't send in a report: they have no rows in catches. Sort by the trip's id.
-- Tables: trips, boats, catches. Columns: the trip's id, boat name, returned
SELECT trips.id, boats.name, returned
FROM trips
JOIN boats ON trips.boat_id = boats.id
LEFT JOIN catches ON catches.trip_id = trips.id
WHERE catches.id IS NULL
ORDER BY trips.id;
