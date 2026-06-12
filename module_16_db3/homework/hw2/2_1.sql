select c.full_name as customer_name, m.full_name as manager_name, o.purchase_amount, o.date
from "order" o
join customer c on o.customer_id = c.customer_id
join manager m on o.manager_id = m.manager_id;
