-- The people who don't have a computer. Column: the person's name
SELECT people.name
FROM people
LEFT JOIN computers ON computers.owner_id = people.id
WHERE computers.id IS NULL;
