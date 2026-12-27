-- EVERY computer with its number of tickets, including the computers with 0.
-- Columns: the computer's name, the number of tickets. Write the whole query yourself.
SELECT computers.name, COUNT(tickets.id)
FROM computers
LEFT JOIN tickets ON tickets.computer_id = computers.id
GROUP BY computers.id;
