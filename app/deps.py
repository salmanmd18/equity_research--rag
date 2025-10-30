from functools import lru_cache

from pydantic import BaseSettings


class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None
    VECTOR_DB_PATH: str = "data/chroma"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
