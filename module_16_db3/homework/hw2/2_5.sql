select c1.full_name as c1_name,
       c2.full_name as c2_name,
       c1.city as c1_city,
       c1.manager_id as c1_manager
from customer c1
join customer c2
    on c1.city = c2.city
    and c1.manager_id = c2.manager_id
    and c1.customer_id < c2.customer_id
