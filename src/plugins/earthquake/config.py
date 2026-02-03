import os
from dotenv import load_dotenv

load_dotenv()

# Base URL for CWA Open Data API
BASE_URL = "https://opendata.cwa.gov.tw/api/v1/rest/datastore"

# API Key from Environment
CWA_API_KEY = os.getenv("CWA_API_KEY")

# Dataset IDs
# E-A0015-001: 顯著有感地震報告 (Significant Felt Earthquakes)
# E-A0016-001: 小區域有感地震報告 (Small Region Earthquakes)
DATAID_SIGNIFICANT = "E-A0015-001"
DATAID_SMALL = "E-A0016-001"

USER_AGENT = "mcp-tw-earthquake/1.0"
