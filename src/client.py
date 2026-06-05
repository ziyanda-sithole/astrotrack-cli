import requests
from requests.exceptions import HTTPError, Timeout, RequestException

class AstroClient:
    """Handles external API calls to the NASA Near-Earth Object (NEO) API."""
    
    BASE_URL = "https://api.nasa.gov/neo/rest/v1/feed"

    def __init__(self, api_key="DEMO_KEY"):
        self.api_key = api_key

    def fetch_neos(self, start_date, end_date):
        """Fetches Near-Earth Objects for a given date range (YYYY-MM-DD)."""
        
        # 1. Prepare the query parameters
        params = {
            "start_date": start_date,
            "end_date": end_date,
            "api_key": self.api_key
        }

        try:
            # 2. Make the HTTP GET request
            # We add a 10-second timeout so the CLI doesn't freeze forever if the network drops
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            
            # 3. Defensive Programming: Check for error status codes (like 404 Not Found or 500 Server Error)
            response.raise_for_status()
            
            # 4. If successful, parse the JSON string into a Python dictionary
            return response.json()

        except HTTPError as http_err:
            print(f"API Error: {http_err}")
        except Timeout:
            print("Network Error: The request timed out. Please check your connection.")
        except RequestException as req_err:
            print(f"Connection Error: {req_err}")
        
        # Return an empty dictionary if the request failed so the rest of the program doesn't crash
        return {}