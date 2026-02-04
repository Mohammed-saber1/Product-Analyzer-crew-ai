from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from .schemas import AllExtractedProducts

class AnalysisSession(BaseModel):
    id: str = Field(..., alias="_id")
    product_name: str
    status: str = "pending" # pending, processing, completed, failed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    results: Optional[AllExtractedProducts] = None
    report_url: Optional[str] = None
    error: Optional[str] = None
