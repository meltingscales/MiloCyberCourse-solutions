-- How many old tickets came from each email domain (the part after the @), in lowercase.
-- Table: old_tickets. Columns: the domain, the number of tickets
SELECT LOWER(SUBSTR(email, INSTR(email, '@') + 1)) AS domain, COUNT(*)
FROM old_tickets
GROUP BY domain;
