# 🇹🇼 Taiwan MCP Hub (台灣生活全功能助手)

一個統一的 Model Context Protocol (MCP) 伺服器，整合了 13 個專為台灣生活設計的 AI 工具。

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
13. **地震報告** (`tw_weather_earthquake`)

---

## 🚀 快速啟動

### 1. 本機運行 (給 Claude Desktop 用)
```bash
python src/server.py --mode stdio
```

### 2. Docker 部署 (提供遠端 API)
```bash
make build
make run
```
服務將運行在 `http://localhost:8000/mcp`。

---

## 🔌 配置範例 (Dive)
- **Type**: `streamable`
- **URL**: `http://localhost:8000/mcp`

---

## 🛠️ 開發與貢獻
本專案採用插件式架構，每個功能的核心邏輯位於 `src/plugins/` 目錄下。
