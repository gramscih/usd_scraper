import requests
import logging

logger = logging.getLogger('usd_scraper')

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        logger.info(f"Data fetched successfully from {url}")
        return response.json()
    except requests.RequestException as e:
        logger.error(f"Error fetching data: {e}")
        return None