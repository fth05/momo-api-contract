# Momo Shop API 測試

此項目測試 Momo 店家詳情 API 的功能和數據契約。

## 概述

使用 pytest 框架對 Momo Shop 詳情查詢 API 進行自動化測試，包括：
- HTTP 狀態碼驗證
- 回傳數據契約驗證（使用 Pydantic）
- 店家訊息字段驗證
- API 回傳結構探索

## 項目結構

### 核心檔案

- **`schemas.py`**: 定義 Pydantic 數據契約模型
  - `MomoAsk`: 店家代號模型
  - `ShopHeader`: 店鋪標頭資訊模型
  - `ShopDetailData`: 店鋪詳情數據模型
  - `DataWrapper`: 數據包裝層模型
  - `ShopDetailContract`: 完整 API 回傳契約模型

- **`test_explore_api.py`**: API 探索工具
  - 直接調用 API 並列印回傳結構
  - 用於理解 API 實際回傳格式

- **`test_api_contract.py`**: 契約驗證測試
  - 驗證 HTTP 狀態碼為 200
  - 驗證回傳數據符合 Pydantic 契約
  - 驗證核心業務邏輯（entpCode 匹配）

## API 端點

- **URL**: `https://3pf.momo.com.tw/shop/app/info/detail/query/v1`
- **方法**: POST
- **Content-Type**: application/json

## 請求範例

```json
{
  "host": "momoshop",
  "data": {
    "entpCode": "TP0007070"
  }
}
```

## 環境設定

### 前置需求

- Python 3.8 或更高版本
- pip 套件管理工具

### 安裝步驟

#### 1. 建立虛擬環境（推薦）

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2. 安裝依賴套件

```bash
pip install -r requirements.txt
```

完成後，可驗證安裝：
```bash
pip list
```

應該會看到以下套件：
- pytest >= 7.4.3
- requests >= 2.31.0
- pydantic >= 2.5.0

## 執行測試

### 執行所有測試

```bash
pytest -v
```

### 執行特定測試檔案

```bash
# 執行 API 契約驗證測試
pytest test_api_contract.py -v
```

### 直接運行 API 探索工具

```bash
python test_explore_api.py
```

會列印 JSON 格式的 API 回傳數據，幫助理解 API 實際結構。

## 測試檔案詳細說明

### schemas.py
定義所有 Pydantic 模型，用於驗證 API 回傳的 JSON 結構和數據類型：
- 所有必填欄位使用 `Field(...)` 標記
- 字串欄位使用 `min_length=1` 確保不為空
- 包含詳細的欄位描述訊息

### test_explore_api.py
用於初步探索 API 的回傳格式

### test_shop_contract.py
主要的契約驗證測試

驗證：
1. HTTP 狀態碼為 200
2. 回傳 JSON 符合 Pydantic 契約
3. 核心字段（entpCode）值正確

## 數據契約

API 回傳的數據應符合以下結構：

```python
{
  "success": bool,
  "resultCode": str,  # 注意：是字串，例如 "200"
  "data": {
    "shopDetailData": {
      "shopHeader": {
        "shopName": str,
        "shopFitRate": str,  # 注意：是字串，例如 "4.8"
        "isFollow": bool,
        "momoAsk": {
          "entpCode": str
        }
      }
    }
  }
}
```