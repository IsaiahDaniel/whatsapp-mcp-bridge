from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "whatsapp-mcp-bridge"
    environment: str = "development"
    log_level: str = "INFO"
    api_host: str = "127.0.0.1"
    api_port: int = 8000
    database_url: str = "sqlite+aiosqlite:///./whatsapp.db"
    whatsapp_session_path: str = "./data/whatsapp-session"
    whatsapp_connector_mode: str = "placeholder"
    mcp_host: str = "127.0.0.1"
    mcp_port: int = 3000


@lru_cache
def get_settings() -> Settings:
    return Settings()
