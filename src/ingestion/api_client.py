import requests
from src.utils.logger import setup_logger

logger = setup_logger("pipeline")

url = "https://dummyjson.com/products"

"""
implementera retries, jsondecodeerror"
"""

def load_api(url: str) -> dict:

    try:
        logger.info(f"Fetching data from {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        logger.info("API data fetched successfully")
        return data

    except requests.exceptions.ConnectionError:
        logger.error("Failed to connect to API")
        raise 

    except requests.exceptions.Timeout:
        logger.error("API request timed out: Timeout Error")
        raise

    except requests.exceptions.HTTPError as e:
        logger.error(f"Failed to fetch API data: {e}")
        raise

    

data = load_api(url)
