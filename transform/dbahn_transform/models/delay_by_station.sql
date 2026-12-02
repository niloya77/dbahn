select
    station_name,
    count(*) as stops,
    round(avg(delay_in_min), 2) as avg_delay_min
from {{ source('raw', 'train_stops') }}
group by station_name
having count(*) >= 1000