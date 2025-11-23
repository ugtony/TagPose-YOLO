# TagPose-YOLO 🏷️

**TagPose-YOLO** 是一個端對端 (End-to-End) 的長方形標籤偵測與關鍵點估計專案。

本專案使用 **YOLOv8-Pose** 模型，不僅能偵測物件的 Bounding Box，還能精確輸出長方形的 **4 個角點 (Keypoints)**，適用於透視矯正、精確定位等應用場景。

專案包含完整的 workflow：
1. 假資料生成
2. 單機版網頁標註工具 (含放大鏡功能)
3. 資料集自動切分
4. 模型訓練
5. 推論與視覺化

## 📦 環境需求

本專案使用 **[uv](https://github.com/astral-sh/uv)** 進行極速 Python 套件管理。

### 1. 安裝 uv
如果你尚未安裝 uv，請執行：

**MacOS / Linux:**
```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
```

**Windows (PowerShell):**
```PowerShell
powershell -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
```

### 2. 專案初始化
在專案根目錄下執行以下指令，uv 會自動讀取 pyproject.toml 並建立虛擬環境：
```bash
uv sync
```

## 📂 專案結構
```Plaintext
TagPose-YOLO/
│
├── datasets/                # (自動生成) 資料集存放區
│   ├── raw_images/          # 原始圖片與標註檔 (.txt)
│   └── tag_project/         # 整理後的 YOLO 訓練格式 (train/val)
│
├── tools/                   # 工具腳本區
│   ├── gen_samples.py       # 生成測試用的假圖片
│   ├── label_tool.html      # [網頁] 標註工具 (Chrome/Edge)
│   └── split_data.py        # 資料整理腳本
│
├── runs/                    # (自動生成) 訓練結果與模型權重
├── custom_tag.yaml          # YOLO 資料集設定檔
├── train.py                 # 訓練腳本
├── predict.py               # 預測腳本
├── pyproject.toml           # uv 依賴設定
├── uv.lock                  # uv 版本鎖定檔
└── README.md                # 專案說明文件
```

## 🚀 執行流程 (Workflow)
請依照以下順序執行。所有 Python 指令皆透過 uv run 執行以確保環境正確。

### 1. 生成測試資料 (Optional)
如果你沒有自己的圖片，可以先用腳本生成 10 張含有隨機長方形的圖片

```Bash
uv run tools/gen_samples.py
```
圖片會生成於 datasets/raw_images/。

### 2. 標註資料 (Labeling)
本專案提供一個單機版 HTML 標註工具，無須安裝額外軟體。

1. 使用 Chrome 或 Edge 瀏覽器打開 tools/label_tool.html。
2. 點擊 "📂 Open Folder"，選擇 datasets/raw_images 資料夾。
3. 開始標註：
- 依序點擊 4 個角點：🔴左上 → 🟢右上 → 🔵右下 → 🟠左下。
- 滑鼠移動時會出現放大鏡輔助對準。
- 按下 Space (空白鍵) 自動存檔並跳至下一張。
- 支援多物件標註，點完 4 點後直接點下一物件即可。

### 3. 整理資料集 (Split Data)
將標註好的 .txt 與圖片依照 8:2 比例切分為訓練集與驗證集，並移動到 YOLO 規範的資料夾結構中。

```Bash
uv run tools/split_data.py
```

### 4. 開始訓練 (Training)
使用 YOLOv8n-pose 預訓練模型進行遷移學習。
```Bash
uv run train.py
```
訓練完成後，最佳權重檔位於： runs/train/tag_pose_exp/weights/best.pt

### 5. 測試與視覺化 (Inference)
隨機讀取一張圖片，載入訓練好的模型並繪製結果（Bounding Box + 4個角點）。
```Bash
uv run predict.py
```