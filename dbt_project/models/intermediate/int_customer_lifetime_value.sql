/*
Intermediate: Customer lifetime value metrics.
Aggregates order history per customer.
*/
with orders as (
    select * from {{ ref('int_orders_enriched') }}
)

select
    customer_id,
    customer_name,
    segment,
    country,
    region,

    -- Order metrics
    count(distinct order_id) as total_orders,
    sum(quantity) as total_items,
    sum(gross_amount) as lifetime_gross,
    sum(net_amount) as lifetime_revenue,
    sum(profit_amount) as lifetime_profit,

    -- Averages
    round(avg(net_amount), 2) as avg_order_value,
    round(avg(quantity), 1) as avg_items_per_order,

    -- Dates
    min(order_date) as first_order_date,
    max(order_date) as last_order_date,
    max(order_date) - min(order_date) as customer_tenure_days,

    -- Segments
    case
        when sum(net_amount) > 50000 then 'VIP'
        when count(distinct order_id) > 20 then 'Loyal'
        when max(order_date) < current_date - interval '90 days' then 'Churned'
        else 'Active'
    end as customer_status

from orders
group by customer_id, customer_name, segment, country, region
