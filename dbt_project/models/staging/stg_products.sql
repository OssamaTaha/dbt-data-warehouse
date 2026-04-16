/*
Staging model for products.
Clean categories, fill nulls, standardize names.
*/
with source as (
    select * from {{ source('raw', 'products') }}
)

select
    product_id,
    trim(product_name) as product_name,
    coalesce(trim(category), 'Uncategorized') as category,
    coalesce(trim(subcategory), 'Other') as subcategory,
    cast(unit_cost as decimal(10, 2)) as unit_cost,
    cast(unit_price as decimal(10, 2)) as unit_price,
    round(unit_price - unit_cost, 2) as unit_margin,
    case
        when unit_cost > 0 then round((unit_price - unit_cost) / unit_cost * 100, 2)
        else 0
    end as margin_pct
from source
