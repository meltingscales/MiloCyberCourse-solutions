-- High-priority tickets, the one that took the most hours first. Same hours? Then the lowest id first.
-- Table: tickets. Columns: id, hours
SELECT id, hours
FROM tickets
WHERE priority = 'high'
ORDER BY hours DESC, id;
