SELECT p.model,
       pc.price,
       l.price,
       pr.price
FROM Product p
LEFT JOIN PC pc
    ON pc.model = p.model
LEFT JOIN Laptop l
    ON l.model = p.model
LEFT JOIN Printer pr
    ON pr.model = p.model
WHERE p.maker = 'B';