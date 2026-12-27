-- One row about all tickets together: how many there are, their total hours, and their average hours.
-- Table: tickets
SELECT COUNT(*), SUM(hours), AVG(hours)
FROM tickets;
