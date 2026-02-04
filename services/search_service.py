from tavily import TavilyClient
from core.config import settings

class SearchService:
    def __init__(self):
        self.client = TavilyClient(api_key=settings.TAVILY_API_KEY)

    def search(self, query: str):
        return self.client.search(query)

search_service = SearchService()
