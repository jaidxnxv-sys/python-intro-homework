import os 
import requests

#api destination
url = ""

#api requests
response = requests.get(url)

#response check
response.raise_for_status()

#json--->py dict
data = response.json()

#extract countries list
countries = data["data"]["objects"]

#loop through list
for item in countries[:10]:
    print(item["names"]["common"])