from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "AI Business Intelligence Platform"
    DEBUG: bool = True
    SECRET_KEY: str = "supersecretkeychangeinproduction"
    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/ai_bi_db"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # LLM API Keys
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
