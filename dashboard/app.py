from pathlib import Path

import duckdb
import streamlit as st

# the database file that dbt created
DB = Path("/Users/nilsilaulucan/Projects/dbahn/transform/dbahn_transform/dev.duckdb")


def load(query):
    con = duckdb.connect(str(DB), read_only=True)
    return con.sql(query).df()


st.title("Deutsche Bahn Delays - August to October 2026")

# 1) by train type
st.header("Average delay by train type")
by_type = load("""
    select train_type, stops, avg_delay_min
    from delay_by_train_type
    order by stops desc
    limit 10
""")
st.bar_chart(by_type, x="train_type", y="avg_delay_min")

# 2) by hour
st.header("Average delay by hour of the day")
by_hour = load("select hour, avg_delay_min from delay_by_hour order by hour")
st.line_chart(by_hour, x="hour", y="avg_delay_min")

# 3) by weekday (sorted Sunday to Saturday by weekday_num)
st.header("Average delay by day of the week")
by_weekday = load("select weekday, avg_delay_min from delay_by_weekday order by weekday_num")
st.bar_chart(by_weekday, x="weekday", y="avg_delay_min", sort=False)

# 4) by station
st.header("Stations with the highest average delay")
by_station = load("""
    select station_name, stops, avg_delay_min
    from delay_by_station
    order by avg_delay_min desc
    limit 10
""")
st.dataframe(by_station)