import requests
import json
from datetime import datetime

def extract_data(symbol="AAPL"):
    api_key = "your_polygon_api_key"
    date = datetime.now().strftime("%Y-%m-%d")
    url = f"https://api.polygon.io/v1/open-close/{symbol}/{date}?adjusted=true&apiKey={api_key}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data
    else:
        print(f"❌ Failed to fetch data: {response.status_code}")
        return None
