import requests
import json
import re
from bs4 import BeautifulSoup
import sys

CPC_API_URL = "https://www.cpc.com.tw/GetOilPriceJson.aspx?type=TodayOilPriceString"

def get_fuel_prices():
    """
    Fetches current fuel prices from CPC Taiwan.
    Returns a dictionary with price data and adjustment info.
    """
    try:
        # CPC often has SSL issues
        requests.packages.urllib3.disable_warnings()
        response = requests.get(CPC_API_URL, timeout=10, verify=False)
        response.raise_for_status()
        
        # The API returns structured JSON
        data = response.json()
        
        # Parse the HTML snippet for adjustment info
        adjustment_text = "Unknown"
        adjustment_amount = 0.0
        
        if "UpOrDown_Html" in data:
            soup = BeautifulSoup(data["UpOrDown_Html"], "html.parser")
            sys_tag = soup.find("b", class_="sys")
            rate_tag = soup.find("i")
            
            if sys_tag:
                direction = sys_tag.get_text(strip=True) # e.g. 調漲, 調降, 不調整
                amount = rate_tag.get_text(strip=True) if rate_tag else "0"
                adjustment_text = f"{direction} {amount}"
        
        # Map prices
        # Based on observation:
        # sPrice1: 92 Unleaded
        # sPrice2: 95 Unleaded
        # sPrice3: 98 Unleaded
        # sPrice4: Alcohol Gasoline
        # sPrice5: Super Diesel
        
        result = {
            "effective_date": data.get("PriceUpdate", ""),
            "adjustment": adjustment_text,
            "prices": {
                "92_unleaded": float(data.get("sPrice1", 0)),
                "95_unleaded": float(data.get("sPrice2", 0)),
                "98_unleaded": float(data.get("sPrice3", 0)),
                "alcohol_gasoline": float(data.get("sPrice4", 0)),
                "diesel": float(data.get("sPrice5", 0)),
                "lpg": float(data.get("sPrice6", 0))
            },
            "unit": "NTD/Liter"
        }
        
        return result

    except Exception as e:
        sys.stderr.write(f"Error fetching CPC data: {e}\n")
        return {"error": str(e)}

if __name__ == "__main__":
    # Test run
    print(json.dumps(get_fuel_prices(), indent=2, ensure_ascii=False))
