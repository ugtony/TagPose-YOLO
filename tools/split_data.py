import os
import shutil
import random
from pathlib import Path

BASE_DIR = Path(".") # 專案根目錄
SOURCE_DIR = BASE_DIR / "datasets" / "raw_images"
DATASET_DIR = BASE_DIR / "datasets" / "tag_project"

def split_dataset(val_ratio=0.2):
    if DATASET_DIR.exists(): shutil.rmtree(DATASET_DIR)
    for split in ['train', 'val']:
        (DATASET_DIR / "images" / split).mkdir(parents=True, exist_ok=True)
        (DATASET_DIR / "labels" / split).mkdir(parents=True, exist_ok=True)

    all_files = list(SOURCE_DIR.glob("*.jpg")) + list(SOURCE_DIR.glob("*.png"))
    valid_pairs = []
    for img_path in all_files:
        txt_path = img_path.with_suffix(".txt")
        if txt_path.exists(): valid_pairs.append((img_path, txt_path))
    
    if not valid_pairs:
        print("❌ 找不到 .txt 標註檔，請先使用 tools/label_tool.html")
        return

    random.shuffle(valid_pairs)
    split_idx = int(len(valid_pairs) * (1 - val_ratio))
    
    for i, (img, txt) in enumerate(valid_pairs):
        split = 'train' if i < split_idx else 'val'
        shutil.copy(img, DATASET_DIR / "images" / split / img.name)
        shutil.copy(txt, DATASET_DIR / "labels" / split / txt.name)

    print(f"✅ 資料整理完成：{DATASET_DIR}")

if __name__ == "__main__":
    split_dataset()