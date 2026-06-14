SELECT DISTINCT b.name
FROM Battles b
JOIN Outcomes o
    ON b.name = o.battle
JOIN Ships s
    ON o.ship = s.name
WHERE s.class = 'Kongo'