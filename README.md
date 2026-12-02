# Deutsche Bahn Delay Analysis

A small data pipeline that downloads one month of Deutsche Bahn train data,
turns it into summary tables, and shows the results in a web dashboard.

The September 2026 dataset has about 14.8 million train stops. The dashboard
answers three questions:

- Which train types are delayed the most?
- At what time of day do delays peak?
- Which stations have the highest average delay?

## How it works

```
ingestion  ->  transform  ->  dashboard
(download)     (dbt)          (Streamlit)
```

| Folder | What it does | Tools |
|---|---|---|
| `ingestion/` | Downloads a monthly Parquet file into `data/` | Python, Hugging Face Hub |
| `transform/dbahn_transform/` | Builds three summary tables from the raw data | dbt, DuckDB |
| `dashboard/` | Shows the tables as charts in the browser | Streamlit |
| `data/` | Raw data (not tracked by Git) | |

`explore.py` holds the first exploratory queries that led to the dbt models.

## Data

The data comes from the Hugging Face dataset
[`piebro/deutsche-bahn-data`](https://huggingface.co/datasets/piebro/deutsche-bahn-data).
Each row is one stop of one train at one station, including `delay_in_min`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install duckdb huggingface_hub dbt-duckdb streamlit
```

## Run

```bash
# 1) download the data (change MONTH in the script to pick another month)
python ingestion/download.py

# 2) build the summary tables
cd transform/dbahn_transform
dbt run
cd ../..

# 3) start the dashboard
streamlit run dashboard/app.py
```

Then open http://localhost:8501.

## dbt models

| Model | Content |
|---|---|
| `delay_by_train_type` | Stops and average delay per train type |
| `delay_by_station` | Stops and average delay per station (stations with at least 1000 stops) |
| `delay_by_hour` | Stops and average delay per hour of the day |

## Known limitations

- File paths in the dbt models and in `dashboard/app.py` are absolute and point
  to this machine's project folder. Change them if the project lives elsewhere.
- Only one month is loaded at a time.
- Averages can hide rare, very long delays.

## Ideas for later

- Load live data from the Deutsche Bahn API
- Automate the pipeline with Dagster
