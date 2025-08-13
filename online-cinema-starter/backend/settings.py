
from pydantic_settings import BaseSettings
from pydantic import BaseModel
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "Online Cinema"
    JWT_SECRET: str = "change-me-in-prod"
    JWT_ALG: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24
    SQLITE_URL: str = "sqlite:///./app.db"
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]
    DEFAULT_LANGUAGE: str = "ru"

settings = Settings()
