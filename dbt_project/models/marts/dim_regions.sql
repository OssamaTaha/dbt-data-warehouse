/*
Dimension: Regions
*/
with customers as (
    select distinct country, city from {{ ref('stg_customers') }}
)

select
    {{ dbt_utils.generate_surrogate_key(['country', 'city']) }} as region_key,
    country,
    city,
    case country
        when 'Egypt' then 'Africa/Cairo'
        when 'UAE' then 'Asia/Dubai'
        when 'Saudi Arabia' then 'Asia/Riyadh'
        when 'Jordan' then 'Asia/Amman'
        when 'Germany' then 'Europe/Berlin'
        else 'UTC'
    end as timezone,
    case
        when country in ('Egypt', 'UAE', 'Saudi Arabia', 'Jordan') then 'Middle East'
        when country = 'Germany' then 'Europe'
        else 'Other'
    end as macro_region
from customers
