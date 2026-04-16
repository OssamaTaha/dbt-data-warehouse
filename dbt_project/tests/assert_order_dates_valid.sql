/*
Test: Order dates must be within valid range.
*/
select *
from {{ ref('fct_orders') }}
where order_date < '2024-01-01' or order_date > current_date + interval '1 day'
