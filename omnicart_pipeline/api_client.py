import requests
from omnicart_pipeline.config_manager import ConfigManager

class APIClient:
    """Handles API requests for product data."""

    def __init__(self):
        config = ConfigManager()
        self.base_url = config.get("API", "base_url")

    def fetch_data(self):
        """Fetches data from the API."""
        try:
            response = requests.get(self.base_url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return []
