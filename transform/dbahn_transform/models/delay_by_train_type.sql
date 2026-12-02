select
    train_type,
    count(*) as stops,
    round(avg(delay_in_min), 2) as avg_delay_min
from {{ source('raw', 'train_stops') }}
group by train_type
