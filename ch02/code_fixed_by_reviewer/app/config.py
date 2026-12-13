# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379/0"
    LOGIN_RATE_LIMIT_MAX_ATTEMPTS: int = 5
    LOGIN_RATE_LIMIT_WINDOW_SECONDS: int = 15 * 60  # 15 minutes
    ACTION_RATE_LIMIT_MAX: int = 100
    ACTION_RATE_LIMIT_WINDOW_SECONDS: int = 60

settings = Settings()
