import requests

# ---------- 1. FETCH DATA FROM API ----------
def fetch_data(url):
    """Fetches data from a public API and returns parsed JSON. Handles connection/HTTP errors."""
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # raises error for bad status codes (404, 500, etc.)
        print(f"[OK] Fetched data from {url}")
        return response.json()
    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out.")
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Request failed: {e}")
    return None


# ---------- 2. PARSE AND DISPLAY JSON ----------
def display_users(users):
    """Prints basic info for each user in the JSON list."""
    if not users:
        print("[ERROR] No data to display.")
        return
    for user in users:
        print(f"ID: {user['id']} | Name: {user['name']} | Email: {user['email']} | City: {user['address']['city']}")


# ---------- 3. FILTER / SEARCH LOGIC ----------
def search_by_city(users, city_name):
    """Filters users whose city matches the given city_name (case-insensitive)."""
    if not users:
        print("[ERROR] No data to search.")
        return []
    results = [u for u in users if u['address']['city'].lower() == city_name.lower()]
    print(f"[OK] Found {len(results)} user(s) in city '{city_name}'")
    return results


def search_by_name_keyword(users, keyword):
    """Filters users whose name contains the given keyword (case-insensitive)."""
    if not users:
        print("[ERROR] No data to search.")
        return []
    results = [u for u in users if keyword.lower() in u['name'].lower()]
    print(f"[OK] Found {len(results)} user(s) matching '{keyword}'")
    return results


# ---------- DEMO / MAIN FLOW ----------
if __name__ == "__main__":
    API_URL = "https://jsonplaceholder.typicode.com/users"

    # Step 1: Fetch data
    users = fetch_data(API_URL)

    # Step 2: Display all users
    print("\n--- All Users ---")
    display_users(users)

    # Step 3: Search by city
    print("\n--- Search: city = 'Gwenborough' ---")
    city_results = search_by_city(users, "Gwenborough")
    display_users(city_results)

    # Step 4: Search by name keyword
    print("\n--- Search: name contains 'Le' ---")
    name_results = search_by_name_keyword(users, "Le")
    display_users(name_results)

    # Step 5: Try fetching from a broken URL (to show error handling)
    print("\n--- Testing error handling with bad URL ---")
    fetch_data("https://jsonplaceholder.typicode.com/invalid_endpoint_xyz")