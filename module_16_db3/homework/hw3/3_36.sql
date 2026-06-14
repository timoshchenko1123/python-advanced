SELECT DISTINCT c.class AS name
FROM Classes c
WHERE c.class IN (SELECT name FROM Ships)
   OR c.class IN (SELECT ship FROM Outcomes)
