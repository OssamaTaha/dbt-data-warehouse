/*
Test: All amounts must be positive.
*/
select *
from {{ ref('fct_orders') }}
where net_amount < 0 or gross_amount < 0 or quantity < 0
