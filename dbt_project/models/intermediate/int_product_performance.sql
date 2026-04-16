/*
Intermediate: Product performance metrics.
Aggregates sales per product.
*/
with orders as (
    select * from {{ ref('int_orders_enriched') }}
)

select
    product_id,
    product_name,
    category,
    subcategory,

    -- Sales metrics
    count(distinct order_id) as total_orders,
    sum(quantity) as total_units_sold,
    sum(net_amount) as total_revenue,
    sum(profit_amount) as total_profit,
    round(avg(net_amount / nullif(quantity, 0)), 2) as avg_unit_revenue,

    -- Customer metrics
    count(distinct customer_id) as unique_customers,

    -- Profitability
    case
        when sum(net_amount) > 0
        then round(sum(profit_amount) / sum(net_amount) * 100, 2)
        else 0
    end as profit_margin_pct

from orders
group by product_id, product_name, category, subcategory
