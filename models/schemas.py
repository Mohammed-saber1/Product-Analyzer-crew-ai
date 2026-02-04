from pydantic import BaseModel, Field
from typing import List, Optional

class AnalysisRequest(BaseModel):
    product_name: str
    websites_list: List[str] = ["www.amazon.eg", "www.jumia.com.eg", "www.noon.com/egypt-en"]
    country_name: str = "Egypt"
    no_keywords: int = 10
    language: str = "English"
    score_th: float = 0.10
    top_recommendations_no: int = 3

class SuggestedSearchQueries(BaseModel):
    queries: List[str] = Field(..., title="Suggested search queries to be passed to the search engine")

class SignleSearchResult(BaseModel):
    title: str
    url: str
    content: str
    score: float
    search_query: str

class AllSearchResults(BaseModel):
    results: List[SignleSearchResult]

class ProductSpec(BaseModel):
    specification_name: str
    specification_value: str

class SingleExtractedProduct(BaseModel):
    page_url: str
    product_title: str
    product_image_url: str
    product_url: str
    product_current_price: float
    product_original_price: Optional[float] = None
    product_discount_percentage: Optional[float] = None
    product_specs: List[ProductSpec]
    agent_recommendation_rank: int
    agent_recommendation_notes: List[str]

class AllExtractedProducts(BaseModel):
    products: List[SingleExtractedProduct]
