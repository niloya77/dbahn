
import duckdb

FILE = "data/monthly_processed_data/data-2026-09.parquet"

# average delay per train type
print(duckdb.sql(f"""
    SELECT train_type,
           COUNT(*) AS stops,
           ROUND(AVG(delay_in_min), 2) AS avg_delay_min
    FROM '{FILE}'
    GROUP BY train_type
    ORDER BY stops DESC
    LIMIT 10
"""))

# 2) average delay by hour of the day
print(duckdb.sql(f"""
    SELECT HOUR(time) AS hour,
           COUNT(*) AS stops,
           ROUND(AVG(delay_in_min), 2) AS avg_delay_min
    FROM '{FILE}'
    GROUP BY hour
    ORDER BY hour
"""))
