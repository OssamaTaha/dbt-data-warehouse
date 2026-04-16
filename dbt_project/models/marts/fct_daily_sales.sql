/*
Fact table: Daily Sales
Grain: one row per day per region
Aggregated from fct_orders.
*/
with orders as (
    select * from {{ ref('fct_orders') }}
)

select
    o.date_key,
    o.region_key,
    count(distinct o.order_id) as total_orders,
    sum(o.net_amount) as total_revenue,
    round(avg(o.net_amount), 2) as avg_order_value,
    count(distinct o.customer_key) as unique_customers,
    sum(o.quantity) as total_items_sold,
    sum(o.profit_amount) as total_profit,
    current_timestamp as calculated_at
from orders o
group by o.date_key, o.region_key
