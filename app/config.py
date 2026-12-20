from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    
    app_name: str = "ragforge-backend"
    database_url: str = "postgresql://ragforge:ragforge_dev@localhost:5432/ragforge"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    opensearch_url: str = "http://localhost:9200"


settings = Settings()
