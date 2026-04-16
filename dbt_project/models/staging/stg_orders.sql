/*
Staging model for orders.
Light cleaning: rename, type cast, dedup.
No business logic here — staging is 1:1 with source.
*/
with source as (
    select * from {{ source('raw', 'orders') }}
),

deduplicated as (
    select *,
        row_number() over (partition by order_id order by created_at desc) as _row_num
    from source
)

select
    order_id,
    customer_id,
    product_id,
    cast(order_date as date) as order_date,
    cast(quantity as integer) as quantity,
    cast(discount_pct as decimal(5, 2)) as discount_pct,
    lower(status) as status,
    created_at
from deduplicated
where _row_num = 1
