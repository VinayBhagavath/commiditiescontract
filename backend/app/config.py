from functools import lru_cache

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    database_url: str = "sqlite:///./clauseguard.db"
    file_storage_path: str = "./uploads"
    cors_origins: str = "http://localhost:3000"

    # Hugging Face Inference API (Qwen or other open chat models)
    huggingface_api_token: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "HUGGINGFACE_API_TOKEN", "HF_TOKEN", "HUGGINGFACE_HUB_TOKEN"
        ),
    )
    hf_model_id: str = Field(
        default="Qwen/Qwen2.5-7B-Instruct",
        validation_alias=AliasChoices("HF_MODEL_ID", "hf_model_id"),
    )

    rate_limit_analyses_per_hour: int = 5


@lru_cache
def get_settings() -> Settings:
    return Settings()
