{% snapshot snap_customers %}

{{
    config(
        target_schema='snapshots',
        unique_key='customer_id',
        strategy='check',
        check_cols=['customer_name', 'email', 'segment', 'country', 'city'],
    )
}}

select * from {{ source('raw', 'customers') }}

{% endsnapshot %}
