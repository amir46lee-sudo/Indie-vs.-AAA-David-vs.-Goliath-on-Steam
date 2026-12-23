"""Download the Steam games dataset (games.csv) from Kaggle.

Usage:
    python download_data.py              # Google Drive in Colab, or ./data on a computer
    python download_data.py my_folder    # any other folder
"""
import shutil
import sys
from pathlib import Path

import kagglehub

DATASET = "fronkongames/steam-games-dataset"
DRIVE = Path("/content/drive/MyDrive")

# Choose the folder: the one the user typed, Google Drive (Colab), or ./data
if len(sys.argv) > 1:
    folder = Path(sys.argv[1])
elif DRIVE.exists():
    folder = DRIVE / "indie-vs-aaa" / "data"
else:
    folder = Path("data")

target = folder / "games.csv"

if target.exists():
    print(f"The file already exists, nothing to download: {target}")
else:
    folder.mkdir(parents=True, exist_ok=True)
    print("Downloading games.csv from Kaggle (this can take a few minutes)...")
    downloaded = Path(kagglehub.dataset_download(DATASET, path="games.csv"))
    shutil.copy(downloaded, target)
    print(f"Saved: {target} ({target.stat().st_size / 1_000_000:.0f} MB)")
