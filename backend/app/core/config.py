"""Application configuration from environment variables."""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Weighbridge ERP SaaS"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Database (PostgreSQL for production, SQLite fallback for local dev)
    DATABASE_URL: str = "sqlite+aiosqlite:///./weighbridge.db"

    # Security
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # SaaS tiers (monthly BDT)
    TIER_STARTER_PRICE: int = 999
    TIER_GROWTH_PRICE: int = 1999
    TIER_ENTERPRISE_PRICE: int = 3999

    # Offline sync
    OFFLINE_SYNC_INTERVAL_SECONDS: int = 30

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()