import requests
import logging

import fetcher
import data_writer

from logging.handlers import RotatingFileHandler
from apscheduler.schedulers.blocking import BlockingScheduler

LOG_FILE = 'scraper.log'

logger = logging.getLogger('usd_scraper')
logger.setLevel(logging.INFO)

handler = RotatingFileHandler(LOG_FILE, maxBytes=1024 * 1024, backupCount=5)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

URL = 'https://dolarboliviahoy.com/api/exchangeData'
APPS = ['Binance', 'Airtm']

def process_data(data):
    new_data = {}
    if data:
        new_data["sell price"] = data.get("sellAveragePrice")
        new_data["buy price"] = data.get("buyAveragePrice")

        for app in data["exchangeData"]:
            if app.get("name") in APPS:
                new_data[f"{app.get('name')} buy price"] = app.get("buy")
                new_data[f"{app.get('name')} sell price"] = app.get("sell")

        data_writer.write_data(new_data)
        logger.info("Data written to file successfully")
    else:
        logger.warning("No data to process")

def start_scraper():
    logger.info("Scraper started")
    try:
        data = fetcher.fetch_data(URL)
        logger.info(f"Data fetched: {data}")
        process_data(data)
    except requests.RequestException as e:
        logger.error(f"Error fetching data: {e}")

scheduler = BlockingScheduler()
scheduler.add_job(start_scraper, 'interval', minutes=5)

if __name__ == '__main__':
    logger.info("Scheduler started")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped")