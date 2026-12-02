from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "transform" / "dbahn_transform" / "dev.duckdb"  # database file
FILE = ROOT / "data" / "monthly_processed_data" / "data-2026-09.parquet"

con = duckdb.connect(str(DB))
con.sql("create schema if not exists raw")  # a folder-like group for raw tables
con.sql(f"create or replace table raw.train_stops as select * from read_parquet('{FILE}')")
print(con.sql("select count(*) as rows from raw.train_stops"))
