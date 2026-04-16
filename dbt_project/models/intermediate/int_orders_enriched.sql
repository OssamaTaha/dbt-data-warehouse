/*
Intermediate: Enriched orders with product and customer data.
Joins staging tables to create a denormalized order view.
*/
with orders as (
    select * from {{ ref('stg_orders') }}
),

products as (
    select * from {{ ref('stg_products') }}
),

customers as (
    select * from {{ ref('stg_customers') }}
)

select
    o.order_id,
    o.order_date,
    o.quantity,
    o.discount_pct,
    o.status,

    -- Customer attributes
    c.customer_id,
    c.customer_name,
    c.email,
    c.segment,
    c.country,
    c.city,
    c.region,

    -- Product attributes
    p.product_id,
    p.product_name,
    p.category,
    p.subcategory,

    -- Calculated amounts
    p.unit_price,
    p.unit_cost,
    round(o.quantity * p.unit_price, 2) as gross_amount,
    round(o.quantity * p.unit_price * (1 - o.discount_pct / 100), 2) as net_amount,
    round(o.quantity * p.unit_cost, 2) as cost_amount,
    round(
        (o.quantity * p.unit_price * (1 - o.discount_pct / 100)) - (o.quantity * p.unit_cost),
        2
    ) as profit_amount

from orders o
left join products p on o.product_id = p.product_id
left join customers c on o.customer_id = c.customer_id
where o.status != 'cancelled'
