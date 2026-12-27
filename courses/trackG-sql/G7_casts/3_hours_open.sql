-- How many hours each old ticket was open, from opened to closed, rounded to 1 decimal. Table: old_tickets.
-- Columns: id, the hours it was open. Write the whole query yourself.
SELECT id, ROUND((julianday(closed) - julianday(opened)) * 24, 1) AS hours_open
FROM old_tickets;
