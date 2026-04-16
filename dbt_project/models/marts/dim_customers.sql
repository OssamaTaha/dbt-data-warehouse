/*
Dimension: Customers (SCD Type 2)
Tracks historical changes with valid_from/valid_to.
*/
{{
    config(
        materialized='table'
    )
}}

with customers as (
    select * from {{ ref('stg_customers') }}
),

-- In production, use dbt snapshots. For simplicity, we materialize current state.
dim as (
    select
        {{ dbt_utils.generate_surrogate_key(['customer_id']) }} as customer_key,
        customer_id,
        customer_name,
        email,
        segment,
        country,
        city,
        region,
        customer_since,
        current_timestamp as valid_from,
        cast('9999-12-31' as timestamp) as valid_to,
        true as is_current
    from customers
)

select * from dim
