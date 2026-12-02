# "Ingestion" means bringing data in. The other stages: transform cleans it, dashboard shows it.
# Hugging Face hosts shared datasets. This script downloads Deutsche Bahn data from there, one file per month.

from huggingface_hub import hf_hub_download

MONTHS = ["2026-08", "2026-09", "2026-10"]

for month in MONTHS:  # repeat for each month in the list
    path = hf_hub_download(
        repo_id="piebro/deutsche-bahn-data",  # which dataset to download from
        repo_type="dataset",  # it is a dataset (not a model)
        filename=f"monthly_processed_data/data-{month}.parquet",  # which file
        local_dir="data",  # where to save it
    )
    print("Downloaded:", path)
