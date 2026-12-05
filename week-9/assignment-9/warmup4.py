import requests

url = "https://realwebsites.com"

try:
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print(f"Error: Received status code {response.status_code}")
    else:
        data = response.json()
        print(data)

except requests.exception.RequestException as e:
    print(f"Network Error: {e}")            