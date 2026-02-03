import sys
import os
import argparse
import importlib.util
from fastmcp import FastMCP

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

mcp = FastMCP("Taiwan-Life-Hub")

def load_plugin_logic(name):
    """Dynamically load the logic module from a submodule."""
    path = os.path.join(os.getcwd(), "plugins", f"mcp-tw-{name}", "src", "logic.py")
    if not os.path.exists(path):
        print(f"Warning: Plugin {name} logic not found at {path}", file=sys.stderr)
        return None
    
    spec = importlib.util.spec_from_file_location(f"{name}_logic", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# --- Registry ---

# 1. Weather
weather_logic = load_plugin_logic("weather")
if weather_logic:
    @mcp.tool(name="tw_weather_forecast")
    async def tw_weather_forecast(location_name: str = "臺北市"):
        """獲取台灣特定縣市 36 小時天氣預報。"""
        return weather_logic.get_forecast_36h(location_name)

    @mcp.tool(name="tw_weather_earthquake")
    async def tw_weather_earthquake(limit: int = 3):
        """獲取台灣最新地震報告。"""
        return weather_logic.get_latest_earthquakes(limit)

# 2. Stock
stock_logic = load_plugin_logic("stock")
if stock_logic:
    @mcp.tool(name="tw_stock_price")
    async def tw_stock_price(symbol: str):
        """獲取台股上市/上櫃個股即時報價。"""
        return str(await stock_logic.fetch_stock_data(symbol))

# 3. Invoice
invoice_logic = load_plugin_logic("invoice")
if invoice_logic:
    @mcp.tool(name="tw_invoice_winning_numbers")
    async def tw_invoice_winning_numbers():
        """獲取台灣統一發票最新中獎號碼。"""
        return str(await invoice_logic.fetch_winning_numbers())

# 4. YouBike
youbike_logic = load_plugin_logic("youbike")
if youbike_logic:
    @mcp.tool(name="tw_youbike_status")
    async def tw_youbike_status(city: str = "Taipei", area: str = None):
        """獲取 YouBike 站點即時資訊。"""
        return str(await youbike_logic.fetch_youbike_data(city, area))

# 5. Parking
parking_logic = load_plugin_logic("parking")
if parking_logic:
    @mcp.tool(name="tw_parking_taipei")
    async def tw_parking_taipei(keyword: str = ""):
        """查詢台北市即時剩餘車位。"""
        if keyword: return str(await parking_logic.search_parking(keyword))
        return str(await parking_logic.fetch_parking_data())

# 6. Fuel
fuel_logic = load_plugin_logic("fuel")
if fuel_logic:
    @mcp.tool(name="tw_fuel_price")
    async def tw_fuel_price():
        """獲取台灣最新油價資訊。"""
        return str(await fuel_logic.fetch_fuel_prices())

# 7. Lotto
lotto_logic = load_plugin_logic("lotto")
if lotto_logic:
    @mcp.tool(name="tw_lotto_results")
    async def tw_lotto_results():
        """獲取台灣大樂透與威力彩開獎結果。"""
        return str(await lotto_logic.fetch_lotto_data())

# 8. Highway
highway_logic = load_plugin_logic("highway")
if highway_logic:
    @mcp.tool(name="tw_highway_traffic")
    async def tw_highway_traffic():
        """獲取台灣國道即時路況。"""
        return str(await highway_logic.fetch_highway_data())

# 9. Calendar
calendar_logic = load_plugin_logic("calendar")
if calendar_logic:
    @mcp.tool(name="tw_calendar_holidays")
    async def tw_calendar_holidays(year: int = 2026):
        """查詢台灣國定假日資訊。"""
        return str(await calendar_logic.fetch_calendar_data(year))

# 10. Reservoirs
reservoir_logic = load_plugin_logic("reservoirs")
if reservoir_logic:
    @mcp.tool(name="tw_reservoir_status")
    async def tw_reservoir_status():
        """獲取全台水庫即時蓄水狀態。"""
        return str(await reservoir_logic.fetch_reservoir_data())

# 11. Travel
travel_logic = load_plugin_logic("travel")
if travel_logic:
    @mcp.tool(name="tw_travel_search")
    async def tw_travel_search(query: str):
        """搜尋台灣旅遊景點與美食。"""
        return str(await travel_logic.search_travel_data(query))

# 12. Job Fair
job_logic = load_plugin_logic("job-fair")
if job_logic:
    @mcp.tool(name="tw_job_fair_list")
    async def tw_job_fair_list():
        """獲取全台最新徵才活動資訊。"""
        return str(job_logic.fetch_job_fairs())

# 13. Earthquake (Dedicated)
earthquake_logic = load_plugin_logic("earthquake")
if earthquake_logic:
    @mcp.tool(name="tw_earthquake_reports")
    async def tw_earthquake_reports(limit: int = 3):
        """獲取台灣最新的顯著有感地震報告。"""
        return str(await earthquake_logic.fetch_earthquake_data(limit))

# --- Runner ---

def main():
    parser = argparse.ArgumentParser(description="Taiwan Life MCP Hub")
    parser.add_argument("--mode", choices=["stdio", "http"], default="stdio")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    if args.mode == "stdio":
        mcp.run()
    else:
        mcp.run(transport="streamable-http", host="0.0.0.0", port=args.port, path="/mcp")

if __name__ == "__main__":
    main()
