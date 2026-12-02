# "Ingestion" means bringing data in. The other stages: transform cleans it, dashboard shows it.
# Hugging Face hosts shared datasets. This script downloads one month of Deutsche Bahn data from there.

from huggingface_hub import hf_hub_download

MONTH = "2026-09"

path = hf_hub_download(
    repo_id="piebro/deutsche-bahn-data",  # which dataset to download from
    repo_type="dataset",  # it is a dataset (not a model)
    filename=f"monthly_processed_data/data-{MONTH}.parquet",  # which file
    local_dir="data",  # where to save it
)

print("Downloaded:", path)
