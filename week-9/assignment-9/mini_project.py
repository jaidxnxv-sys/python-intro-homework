import os

import requests

#api
API_KEY = os.getenv("REST_COUNTRIES_API_KEY")
headers = {"Authorization": f"Bearer {API_KEY}"}
#url
URL = ("https://api.restcountries.com/countries/v5"
       "?response_fields=names.common,capitals,region,population")


def get_countries():
    #Fetch and normalize country data from the REST Countries API.
    try:
        response = requests.get(URL, headers=headers, timeout=10)

        if response.status_code != 200:
            print(f"Error: Received status code {response.status_code}")
            return None

        data = response.json()

        objects = data.get("data", {}).get("objects")
        if objects is None:
            print("Error: Unexpected response format from the API")
            return None

        countries = []
        for country in objects:
            names = country.get("names", {})
            capitals = country.get("capitals", [])

            countries.append({
                "name": names.get("common", "Unknown")
                        if isinstance(names, dict) else "Unknown",
                "capital": capitals[0].get("name", "Unknown")
                           if capitals and isinstance(capitals[0], dict)
                           else "Unknown",
                "region": country.get("region", "Unknown") or "Unknown",
                "population": country.get("population", 0),
            })

        return countries

    except requests.exceptions.RequestException as error:
        print(f"Network Error: {error}")
        return None
    except (TypeError, ValueError) as error:
        print(f"Error processing API response: {error}")
        return None


def find_country(countries, search_name):
    """Find a country by its common name, ignoring case."""
    if not countries:
        return None

    search_name = search_name.strip().lower()
    if not search_name:
        return None

    for country in countries:
        country_name = country.get("name", "")
        if isinstance(country_name, str) and country_name.lower() == search_name:
            return country

    return None


def display_country(country):
    """Print information for a normalized country dictionary."""
    print("--- Country Information ---")
    print(f"Name: {country.get('name', 'Unknown')}")
    print(f"Capital: {country.get('capital', 'Unknown')}")
    print(f"Region: {country.get('region', 'Unknown')}")
    print(f"Population: {country.get('population', 'Unknown')}")
    print("--------------------------")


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


if __name__ == "__main__":
    main()