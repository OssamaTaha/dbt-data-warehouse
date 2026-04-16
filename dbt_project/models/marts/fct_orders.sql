/*
Fact table: Orders
Grain: one row per order line
Joins enriched orders with dimension surrogate keys.
*/
{{
    config(
        materialized='incremental',
        unique_key='order_id',
        incremental_strategy='merge'
    )
}}

with orders as (
    select * from {{ ref('int_orders_enriched') }}
    {% if is_incremental() %}
    where order_date > (select max(order_date) from {{ this }})
    {% endif %}
),

dim_customers as (
    select customer_key, customer_id from {{ ref('dim_customers') }} where is_current = true
),

dim_products as (
    select product_key, product_id from {{ ref('dim_products') }}
),

dim_dates as (
    select date_key, full_date from {{ ref('dim_dates') }}
),

dim_regions as (
    select region_key, country, city from {{ ref('dim_regions') }}
)

select
    o.order_id,
    dc.customer_key,
    dp.product_key,
    dd.date_key,
    dr.region_key,
    o.order_date,
    o.quantity,
    o.unit_price,
    o.unit_cost,
    o.discount_pct,
    o.gross_amount,
    o.net_amount,
    o.cost_amount,
    o.profit_amount,
    o.status
from orders o
left join dim_customers dc on o.customer_id = dc.customer_id
left join dim_products dp on o.product_id = dp.product_id
left join dim_dates dd on o.order_date = dd.full_date
left join dim_regions dr on o.country = dr.country and o.city = dr.city
