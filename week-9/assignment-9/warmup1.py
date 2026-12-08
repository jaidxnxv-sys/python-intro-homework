import os 
import requests

#api request
response = requests.get("https://api.agify.io/?name=micheal")

#status code 
print("Status Code:", response.status_code)

#json response
print("Response:", response.json())