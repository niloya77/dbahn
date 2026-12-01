#ingestion verinin içeri alınması demek, transform veri düzenler, dashboard gösterir
#hugigngfacede veri setleri paylaşınır deutsche bahn verileri orda seçtiği ayın verisini alacak

from huggingface_hub import hf_hub_download

MONTH = "2026-09"

path = hf_hub_download(
    repo_id="piebro/deutsche-bahn-data", #hangi veri setinden
    repo_type="dataset", #bir veri seti
    filename=f"monthly_processed_data/data-{MONTH}.parquet", # hangi dosya
    local_dir="data", # nereye kaydedilsin
)

print("Downloaded:", path)