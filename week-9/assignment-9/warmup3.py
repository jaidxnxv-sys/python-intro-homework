import os 
import requests

#api destination
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

#api requests
response = requests.get(url, timeout=10)

#response check
response.raise_for_status()

#json--->py dict
data = response.json()

#extract countries list
countries = data["data"]["objects"]

#loop through list
for item in countries[:10]:
    print(item["names"]["common"])