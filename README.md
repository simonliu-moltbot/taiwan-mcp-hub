# 🇹🇼 Taiwan MCP Hub (台灣生活全功能助手)

一個統一的 Model Context Protocol (MCP) 伺服器，透過 **Git Submodules** 整合了 13 個專為台灣生活設計的 AI 工具。

## 📦 整合功能清單
1.  **天氣預報** (`tw_weather_forecast`)
2.  **即時股市** (`tw_stock_price`)
3.  **發票對獎** (`tw_invoice_winning_numbers`)
4.  **YouBike 狀態** (`tw_youbike_status`)
5.  **台北停車位** (`tw_parking_taipei`)
6.  **即時油價** (`tw_fuel_price`)
7.  **樂透開獎** (`tw_lotto_results`)
8.  **國道路況** (`tw_highway_traffic`)
9.  **台灣行事曆** (`tw_calendar_holidays`)
10. **水庫蓄水量** (`tw_reservoir_status`)
11. **旅遊搜尋** (`tw_travel_search`)
12. **徵才活動** (`tw_job_fair_list`)
13. **地震報告** (`tw_earthquake_reports`)

---

## 🏗 架構說明
本專案採用 **Sub-repo (Git Submodule)** 架構。每個工具（如 `mcp-tw-weather`）都是一個獨立的儲存庫，作為本專案的子模組掛載在 `plugins/` 目錄下。

**優點**：
- **開發分離**：你可以繼續在各自的專案中進行修改與測試。
- **一鍵同步**：在本專案執行同步指令，即可獲取所有子專案的最新邏輯。
- **單一服務**：只需啟動一個 Hub，即可同時使用所有功能。

---

## 🚀 快速啟動

### 1. 複製專案並同步子模組
```bash
git clone https://github.com/simonliu-moltbot/taiwan-mcp-hub
cd taiwan-mcp-hub
make sync
```

### 2. 本機運行 (給 Claude Desktop 用)
```bash
python src/server.py --mode stdio
```

### 3. Docker 部署 (提供遠端 API)
```bash
make build
make run
```
服務將運行在 `http://localhost:8000/mcp`。

---

## 🔄 同步子專案邏輯
當你在個別的 MCP 專案修改並推送到 GitHub 後，回到本專案執行：
```bash
make sync
```
接著重新啟動服務或重新 Build Docker 即可吃到最新的邏輯。
