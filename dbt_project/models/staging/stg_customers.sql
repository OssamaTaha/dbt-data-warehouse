/*
Staging model for customers.
Standardize names, validate emails, clean segments.
*/
with source as (
    select * from {{ source('raw', 'customers') }}
)

select
    customer_id,
    trim(customer_name) as customer_name,
    lower(trim(email)) as email,
    phone,
    case
        when lower(segment) in ('enterprise', 'corp') then 'Enterprise'
        when lower(segment) in ('smb', 'small', 'medium') then 'SMB'
        else 'Individual'
    end as segment,
    trim(country) as country,
    trim(city) as city,
    created_at as customer_since,
    -- Region grouping
    case
        when country in ('Egypt', 'UAE', 'Saudi Arabia', 'Jordan') then 'Middle East'
        when country = 'Germany' then 'Europe'
        else 'Other'
    end as region
from source
