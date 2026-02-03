import requests
import sys
from typing import List, Dict, Any, Optional
from . import config

def _fetch_cwa(data_id: str, limit: int = 3) -> Dict[str, Any]:
    """
    Fetch data from CWA API.
    """
    if not config.CWA_API_KEY:
        return {"error": "Missing CWA_API_KEY. Please configure it in your environment."}

    params = {
        "Authorization": config.CWA_API_KEY,
        "format": "JSON",
        "limit": limit,
        "sort": "time" 
    }
    
    url = f"{config.BASE_URL}/{data_id}"
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        sys.stderr.write(f"Error fetching {data_id}: {e}\n")
        return {"error": str(e)}

def _parse_earthquake_data(raw_item: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simplify the verbose CWA earthquake structure.
    """
    try:
        info = raw_item.get("EarthquakeInfo", {})
        epicenter = info.get("Epicenter", {})
        mag = info.get("EarthquakeMagnitude", {})
        
        # Extract max intensity (general)
        intensity = raw_item.get("Intensity", {}).get("ShakingArea", [])
        max_intensity = "Unknown"
        if intensity:
            # Usually the first one or we look for "Maximum"
            # In simplified view, just take the report content or parse 'AreaIntensity'
            pass

        return {
            "No": raw_item.get("EarthquakeNo"),
            "Time": info.get("OriginTime"),
            "Location": epicenter.get("Location"),
            "Magnitude": mag.get("MagnitudeValue"),
            "Depth": f"{info.get('FocalDepth')} km",
            "Report": raw_item.get("ReportContent"),
            "Url": raw_item.get("WebUrl")
        }
    except Exception as e:
        sys.stderr.write(f"Error parsing item: {e}\n")
        return raw_item

def get_significant_earthquakes(limit: int = 3) -> List[Dict[str, Any]]:
    """
    Get recent significant felt earthquakes (numbered).
    """
    data = _fetch_cwa(config.DATAID_SIGNIFICANT, limit)
    if "error" in data:
        return [data]
    
    if data.get("success") != "true":
        return [{"error": "API returned failure status"}]
        
    raw_list = data.get("records", {}).get("Earthquake", [])
    return [_parse_earthquake_data(item) for item in raw_list]

def get_small_region_earthquakes(limit: int = 3) -> List[Dict[str, Any]]:
    """
    Get recent small region earthquakes (un-numbered).
    """
    data = _fetch_cwa(config.DATAID_SMALL, limit)
    if "error" in data:
        return [data]
        
    if data.get("success") != "true":
        return [{"error": "API returned failure status"}]

    raw_list = data.get("records", {}).get("Earthquake", [])
    return [_parse_earthquake_data(item) for item in raw_list]
