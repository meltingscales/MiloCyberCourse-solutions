-- Each computer that has an owner, with the owner's name. Columns: the computer's name, the person's name
SELECT computers.name, people.name
FROM computers
JOIN people ON computers.owner_id = people.id;
