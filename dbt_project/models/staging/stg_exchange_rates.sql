/*
Staging model for exchange rates.
*/
with source as (
    select * from {{ source('raw', 'exchange_rates') }}
)

select
    base_currency,
    target_currency,
    cast(rate as decimal(20, 8)) as rate,
    cast(effective_date as date) as effective_date
from source
