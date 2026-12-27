-- The old tickets with the word password anywhere in the note. Table: old_tickets. Columns: id, note
SELECT id, note
FROM old_tickets
WHERE note LIKE '%password%';
