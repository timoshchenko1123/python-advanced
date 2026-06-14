select c.full_name as customer_name, o.order_no
from "order" o
join customer c
    on c.customer_id = o.customer_id
where o.manager_id is null