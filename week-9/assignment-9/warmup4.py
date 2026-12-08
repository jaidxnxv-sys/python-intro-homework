import os

import requests

#api key
API_KEY = os.getenv("REAL_WEBSITES_API_KEY")
headers = {"Authorization": f"Bearer {API_KEY}"}

#url for api
url = "https://realwebsites.com"

try:
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        print(f"Error: Received status code {response.status_code}")
    else:
        data = response.json()
        print(data)

except requests.exceptions.RequestExceptions as e:
    print(f"Network Error: {e}")            