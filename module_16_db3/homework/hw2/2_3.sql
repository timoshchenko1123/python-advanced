select o.order_no, m.full_name as m_name, c.full_name as c_name
from "order" o
join manager m
    on o.manager_id = m.manager_id
join customer c
    on o.customer_id = c.customer_id
where c.customer_id != m.manager_id
    or m.city is null
    or c.city is null
