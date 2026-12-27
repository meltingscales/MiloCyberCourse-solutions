-- The high-priority tickets, with the name of the computer. Columns: the ticket's id, the computer's name, category
SELECT tickets.id, computers.name, category
FROM tickets
JOIN computers ON tickets.computer_id = computers.id
WHERE priority = 'high';
