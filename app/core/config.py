from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    PROJECT_NAME: str = "LuminaLib"
    DEBUG: bool = False

    # Security
    JWT_SECRET: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"

    # Database
    DATABASE_URL: str

    # Storage
    STORAGE_PROVIDER: str = "local" # local | s3
    LOCAL_STORAGE_PATH: str = "./uploads"

    # LLM
    LLM_PROVIDER: str = "mock" # ollama | groq | mock
    OLLAMA_BASE_URL: str = "http://ollama:11434"
    GROQ_API_KEY: Optional[str] = None
    GROQ_MODEL: str = "mixtral-8x7b-32768"

    # Recommendation
    RECOMMENDATION_ENGINE: str = "content_based"

settings = Settings()
