import os

import requests 

API_KEY = os.getenv("REST_COUNTRIES_API_KEY")
headers = {"Authorization": f"Bearer {API_KEY}"}

url = ("https://api.restcountries.com/countries/v5"
    "?response_fields=names.common,capitals,region,population")

def get_countries():
 try:
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        print(f"Error: Recieved status code {response.status_code}")
        return None

    data = response.json()

    #new v5 returns data 
    if "data" in data and "objects" in data ["data"]:
        return data["data"]["objects"]

    return data 

 except requests.exceptions.RequestsException as e:
    print(f"Network Error: {e}")
    return None


def find_country(countries, search_name):
   search_name = search_name.lower()

   for country in countries:
      names = country.get("names", {})
      country_name = names.get("common", "")

      if country_name.lower() == search_name:
         return country
   return None

def display_country(country):
   name = country.get("name", {}).get("common", "Unknown")
   region = country.get("region", "Unknown")
   population = country.get("population", "Unknown")

   capitals = country.get("capitals", [])
   if capitals:
      capital = capitals[0].get("name" "Unknown")
   else:
      capitals = "Unknown"

   print("\m--- Country Information ---")
   print(f"Name: {name}")
   print(f"Capital: {capital}")
   print(f"Region: {region}")
   print(f"Population: {population}")
   print("-------------------------")

def main():
    print("Loading country data...")

    countries = get_countries()

    if not countries:
        return

    while True:
        search = input("\nEnter a country name (or 'exit'): ").strip()

        if search.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        country = find_country(countries, search)
        if country:
            display_country(country)
        else:
            print(f"Country '{search}' not found.")