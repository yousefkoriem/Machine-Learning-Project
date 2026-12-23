"""Download the PaySim1 dataset from Kaggle into data/raw/ using data/raw/.env."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

RAW_DIR = Path(__file__).resolve().parent
ENV_PATH = RAW_DIR / ".env"


def main() -> None:
    if not ENV_PATH.exists():
        print(f"[ERROR] Missing {ENV_PATH}. Copy .env.example to .env and add your Kaggle credentials.")
        sys.exit(1)

    load_dotenv(ENV_PATH, override=True)

    username = os.getenv("KAGGLE_USERNAME", "").strip()
    key = os.getenv("KAGGLE_KEY", "").strip()
    token = os.getenv("KAGGLE_API_TOKEN", "").strip()

    if not token and not (username and key):
        print(
            "[ERROR] Kaggle credentials not configured in data/raw/.env.\n"
            "Set either KAGGLE_USERNAME + KAGGLE_KEY or KAGGLE_API_TOKEN, then re-run."
        )
        sys.exit(1)

    dataset = os.getenv("KAGGLE_DATASET", "ealaxi/paysim1").strip()
    unzip = os.getenv("UNZIP_DATASET", "true").strip().lower() in {"1", "true", "yes"}

    # Import after loading .env so kaggle picks up environment variables cleanly
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()

    print(f"Downloading '{dataset}' into {RAW_DIR} (unzip={unzip})...")
    api.dataset_download_files(dataset, path=str(RAW_DIR), unzip=unzip, quiet=False)

    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if csv_files:
        print("\nDownload complete. Found CSV file(s):")
        for f in csv_files:
            size_mb = f.stat().st_size / (1024 * 1024)
            print(f"  - {f.name} ({size_mb:.1f} MB)")
    else:
        print("\nDownload finished. Check data/raw/ for the downloaded archive.")


if __name__ == "__main__":
    main()
