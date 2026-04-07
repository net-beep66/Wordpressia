import requests
from dotenv import load_dotenv
import os

class WordPressAPI:
    def __init__(self, base_url=None, user=None, password=None):
        load_dotenv()

        base_url = base_url or os.getenv("WP_URL")
        user = user or os.getenv("WP_USER")
        password = password or os.getenv("WP_PASSWORD")

        if not base_url or not user or not password:
            raise ValueError("Missing WordPress API credentials")

        self.base = base_url.rstrip("/")
        self.auth = (user, password)

    def create_page(self, title: str, content: str):
        payload = {
            "title": title,
            "content": content,
            "status": "publish"
        }
        r = requests.post(
            f"{self.base}/wp-json/wp/v2/pages",
            json=payload,
            auth=self.auth
        )
        r.raise_for_status()
        return r.json()
