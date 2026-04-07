import requests
from dotenv import load_dotenv
import os

class WooCommerceAPI:
    def __init__(self, base_url=None, consumer_key=None, consumer_secret=None):
        load_dotenv()

        base_url = base_url or os.getenv("WC_URL")
        consumer_key = consumer_key or os.getenv("WC_KEY")
        consumer_secret = consumer_secret or os.getenv("WC_SECRET")

        if not base_url or not consumer_key or not consumer_secret:
            raise ValueError("Missing WooCommerce API credentials")

        self.base = base_url.rstrip("/")
        self.auth = (consumer_key, consumer_secret)

    def get_orders(self):
        r = requests.get(
            f"{self.base}/wp-json/wc/v3/orders",
            auth=self.auth
        )
        r.raise_for_status()
        return r.json()
