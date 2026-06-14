select c.full_name as customer_name
from customer c
where c.customer_id not in (
    select customer_id
    from "order")


select c.full_name as customer_name
from customer c
left join "order" o
    on c.customer_id = o.customer_id
where o.order_no is null;


