from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional

class Settings(BaseSettings):
    # API Keys
    AGENTOPS_API_KEY: str = "AgentOPS_Api"
    TAVILY_API_KEY: str = "tvly-api"
    SCRAPEGRAPH_API_KEY: str = "scrapegraph-api"
    
    # LLM Config
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "ollama/qwen2.5:7b"
    
    # MongoDB Config
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "product_analyzer"
    
    # App Config
    OUTPUT_DIR: str = "./assets/reports"
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
