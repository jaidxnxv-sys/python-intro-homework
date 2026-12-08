import requests

#api destination
url = "https://api.agify.io/?name=michael"

#api request
response = requests.get(url)

#json--->py dict
data = response.json()

#print specific data
print("Name:", data.get("name"))
print("Predicted Age:", data.get("age"))

#invalid request
birthday = data.get("Birthday", "Not Available")
print("Birthday:", birthday)