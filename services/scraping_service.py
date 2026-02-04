from scrapegraph_py import Client
from core.config import settings
from models.schemas import SingleExtractedProduct
import json

class ScrapingService:
    def __init__(self):
        self.client = Client(api_key=settings.SCRAPEGRAPH_API_KEY)

    def smart_scrape(self, page_url: str):
        details = self.client.smartscraper(
            website_url=page_url,
            user_prompt="Extract ```json\n" + SingleExtractedProduct.schema_json() + "```\n From the web page"
        )
        return {
            "page_url": page_url,
            "details": details
        }

scraping_service = ScrapingService()
