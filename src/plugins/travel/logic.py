import httpx
import sys
from typing import List, Dict, Any, Optional

try:
    from config import TAIPEI_TRAVEL_API_URL, USER_AGENT
except ImportError:
    from .config import TAIPEI_TRAVEL_API_URL, USER_AGENT

async def fetch_taipei_travel(endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    url = f"{TAIPEI_TRAVEL_API_URL}/{endpoint}"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json"
    }
    async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
        try:
            response = await client.get(url, headers=headers, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching from {url}: {e}", file=sys.stderr)
            return {}

async def get_attractions(category_id: Optional[int] = None, page: int = 1) -> List[Dict[str, Any]]:
    params = {"page": page}
    if category_id:
        params["categoryIds"] = category_id
    
    data = await fetch_taipei_travel("Attractions/All", params)
    return data.get("data", [])

async def search_attractions(keyword: str) -> List[Dict[str, Any]]:
    # Filter by keyword in name or introduction
    all_data = await get_attractions(page=1)
    results = [
        item for item in all_data
        if keyword.lower() in item.get("name", "").lower() or keyword.lower() in item.get("introduction", "").lower()
    ]
    return results

async def get_events(page: int = 1) -> List[Dict[str, Any]]:
    data = await fetch_taipei_travel("Events/All", {"page": page})
    return data.get("data", [])

async def get_tours(page: int = 1) -> List[Dict[str, Any]]:
    data = await fetch_taipei_travel("Tours/All", {"page": page})
    return data.get("data", [])

async def get_hotels(page: int = 1) -> List[Dict[str, Any]]:
    data = await fetch_taipei_travel("Accommodation/All", {"page": page})
    return data.get("data", [])
