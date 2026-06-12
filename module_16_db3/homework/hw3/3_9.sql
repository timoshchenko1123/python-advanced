select distinct p.maker
from product p
join PC pc
    on p.model = pc.model
where pc.speed >= 450

--но лучше наверно через exists, но я тренируюсь с join