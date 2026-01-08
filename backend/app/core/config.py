from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    APP_NAME: str = "AI News Analyzer"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api"
    
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ai_news_analyzer.db")
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production-please-make-it-secure")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
    
    HF_API_TOKEN: Optional[str] = os.getenv("HF_API_TOKEN", None)
    
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024
    RATE_LIMIT: str = "10/minute"
    
    CORS_ORIGINS: list = [
        "http://localhost:5000",
        "http://localhost:5173",
        "http://127.0.0.1:5000",
        "http://127.0.0.1:5173",
    ]
    
    class Config:
        case_sensitive = True


settings = Settings()
