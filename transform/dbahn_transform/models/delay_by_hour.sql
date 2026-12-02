select
    hour(time) as hour,
    count(*) as stops,
    round(avg(delay_in_min), 2) as avg_delay_min
from read_parquet('/Users/nilsilaulucan/Projects/dbahn/data/monthly_processed_data/data-2026-09.parquet')
group by hour