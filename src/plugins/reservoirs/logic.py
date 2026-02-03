import httpx
from typing import List, Dict, Any, Optional

API_URL = "https://www.taiwanstat.com/waters/latest"

async def fetch_reservoir_data() -> str:
    """
    從台灣即時水情 API 獲取真實的水庫蓄水量數據。
    """
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(API_URL)
            response.raise_for_status()
            data = response.json()
            
            # API returns a list with one object containing all reservoirs
            if isinstance(data, list) and len(data) > 0:
                reservoirs = data[0]
                formatted_list = []
                for key, val in reservoirs.items():
                    formatted_list.append({
                        "name": val.get("name", key),
                        "percentage": f"{val.get('percentage', 0)}%",
                        "volumn": f"{val.get('volumn', 0)} 萬立方公尺",
                        "update_at": val.get("updateAt", "N/A")
                    })
                return str(formatted_list)
            return "無法解析水庫數據。"
    except Exception as e:
        return f"擷取即時水情失敗: {str(e)}"

async def search_reservoir(name: str) -> str:
    """
    根據名稱查詢特定水庫的真實即時狀態。
    """
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(API_URL)
            response.raise_for_status()
            data = response.json()
            
            if isinstance(data, list) and len(data) > 0:
                reservoirs = data[0]
                # Search for matching name
                results = []
                for key, val in reservoirs.items():
                    if name in val.get("name", "") or name in key:
                        results.append({
                            "name": val.get("name", key),
                            "percentage": f"{val.get('percentage', 0)}%",
                            "volumn": f"{val.get('volumn', 0)} 萬立方公尺",
                            "update_at": val.get("updateAt", "N/A"),
                            "daily_netflow": val.get("daliyNetflow", "N/A")
                        })
                
                if results:
                    return str(results)
                return f"找不到包含 '{name}' 的水庫資訊。"
            return "無法讀取資料庫。"
    except Exception as e:
        return f"查詢失敗: {str(e)}"
