/*
Test: All fact orders must have valid dimension keys.
*/
select f.order_id
from {{ ref('fct_orders') }} f
left join {{ ref('dim_customers') }} dc on f.customer_key = dc.customer_key
left join {{ ref('dim_products') }} dp on f.product_key = dp.product_key
where dc.customer_key is null or dp.product_key is null
