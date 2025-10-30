from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Grade & Tax Analyzer API"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "API for grade and tax calculation and analysis"
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: List[AnyHttpUrl] = ["http://localhost:3000", "http://localhost"]

    # Add host/port and optional scheme
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    SCHEME: str = "http"

    DATABASE_ECHO: bool = False

    class Config:
        env_file = ".env"

    @property
    def BASE_URL(self) -> str:
        return f"{self.SCHEME}://{self.HOST}:{self.PORT}"

settings = Settings()
