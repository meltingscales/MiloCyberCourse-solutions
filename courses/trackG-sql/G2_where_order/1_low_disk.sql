-- Computers with less than 20 GB free. Table: computers. Columns: name, disk_free_gb
SELECT name, disk_free_gb
FROM computers
WHERE disk_free_gb < 20;
