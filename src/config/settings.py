"""Layered configuration: defaults -> env vars -> secrets."""
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # App
    app_env: str = Field(default="development")
    app_debug: bool = Field(default=False)

    # Paths
    data_path: str = Field(default="./data")
    model_path: str = Field(default="./models")
    log_path: str = Field(default="./logs")

    # API
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000)
    api_workers: int = Field(default=4)

    # Database
    db_url: str = Field(default="sqlite:///./app.db")

    # LLM
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    # Monitoring
    log_level: str = Field(default="INFO")

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
