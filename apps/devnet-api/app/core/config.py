### Configuration settings for the application
from functools import lru_cache
from typing import Literal
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """ Application Settings """
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False, env_file_encoding="utf-8")

    # API settings
    api_env: Literal["development", "staging", "production"] = "development"
    api_secret: str = Field(min_length=32)
    api_cors_origins: list[str] = Field(default_factory=list)

    # Database settings
    db_url: str
    redis_url: str

    # Token settings
    token_expire_minutes: int = 60 * 24 * 7  # 7 days
    refresh_token_expire_minutes: int = 60 * 24 * 30  # 30 days
    jwt_algo: str = "HS256"

    # AI settings
    anthropic_api_key: str
    ai_model_fast: str = "claude-haiku-20251001"
    ai_model_default: str = "claude-sonnet-4-6"
    ai_model_deep: str = "claude-opus-4-6"
    ai_daily_limit: int = 50

    @field_validator("api_cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",") if i.strip()]
        return v

@lru_cache()
def get_settings() -> Settings:
    """ Get the application settings, cached for performance """
    return Settings()

# Get cached settings
settings = get_settings()