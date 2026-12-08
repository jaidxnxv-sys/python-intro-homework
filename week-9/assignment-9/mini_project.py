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



    """Find a country by its common name, ignoring case."""
def find_country(countries, search_name):
    """Find all countries whose names contain the search term, ignoring case."""
    if not countries:
        return []

    search_name = search_name.strip().lower()
    if not search_name:
        return []

    matches = []

    for country in countries:
        country_name = country.get("name", "")

        if (
            isinstance(country_name, str)
            and search_name in country_name.lower()
        ):
            matches.append(country)

    return matches 


def display_country(country):
    """Print information for a normalized country dictionary."""
    print("--- Country Information ---")
    print(f"Name: {country.get('name', 'Unknown')}")
    print(f"Capital: {country.get('capital', 'Unknown')}")
    print(f"Region: {country.get('region', 'Unknown')}")
    print(f"Population: {country.get('population', 'Unknown')}")
    print("--------------------------")

#region filter
def filter_by_region(countries, region):
    """Return countries whose region matches case-insensitively."""
    if not countries or not isinstance(region, str):
        return []

    region = region.strip().lower()
    if not region:
        return []

    matches = []
    for country in countries:
        country_region = country.get("region")
        if isinstance(country_region, str) and country_region.strip().lower() == region:
            matches.append(country)

    return matches

#main
def main():
    print("Loading country data...")

    countries = get_countries()

    if not countries:
        return

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            search = input("Enter a country name: ").strip()

            matches = find_country(countries, search)
            
           #countries = find_country(countries, search)
            if matches:
                for country in matches:
                    display_country(country)
            else:
                print(f"Country '{search}' not found.")

        elif choice == "2":
            region = input(
                "Enter a region (Africa, Americas, Asia, Europe, Oceania): "
            ).strip()

            matches = filter_by_region(countries, region)

            if matches:
                matches.sort(key=lambda country: country['population'], reverse=True)
                

                for country in matches:
                    display_country(country)
            else:
                print(f"No countries found in region '{region}'.")


#3
        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()