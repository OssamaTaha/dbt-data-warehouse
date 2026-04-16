/*
Dimension: Dates (generated)
Creates a date spine from 2024-01-01 to 2027-12-31.
*/
{{
    config(materialized='table')
}}

with date_spine as (
    {{ dbt_utils.date_spine(
        datepart="day",
        start_date="cast('2024-01-01' as date)",
        end_date="cast('2027-12-31' as date)"
    ) }}
)

select
    cast(to_char(date_day, 'YYYYMMDD') as integer) as date_key,
    cast(date_day as date) as full_date,
    extract(year from date_day) as year,
    extract(quarter from date_day) as quarter,
    extract(month from date_day) as month,
    to_char(date_day, 'Month') as month_name,
    extract(day from date_day) as day,
    to_char(date_day, 'Day') as day_of_week,
    extract(dow from date_day) as day_of_week_num,
    extract(doy from date_day) as day_of_year,
    extract(week from date_day) as week_of_year,
    case when extract(dow from date_day) in (0, 6) then true else false end as is_weekend,
    case
        when extract(month from date_day) = 1 and extract(day from date_day) = 1 then true  -- New Year
        when extract(month from date_day) = 7 and extract(day from date_day) = 4 then true  -- US Independence
        when extract(month from date_day) = 12 and extract(day from date_day) = 25 then true  -- Christmas
        else false
    end as is_holiday
from date_spine
