-- EVERY computer with its owner's name, or 'nobody' if it has no owner. Columns: the computer's name, the owner
SELECT computers.name, COALESCE(people.name, 'nobody')
FROM computers
LEFT JOIN people ON computers.owner_id = people.id;
