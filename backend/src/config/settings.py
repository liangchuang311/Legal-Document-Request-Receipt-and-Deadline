from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@localhost:5432/legal_docs"
    app_name: str = "Legal Document Request System"
    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
