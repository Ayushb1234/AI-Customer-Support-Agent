"""Application settings, loaded from environment variables / .env.

Every variable uses the SUPPORTIQ_ prefix, e.g. SUPPORTIQ_DATABASE_URL.
"""

from __future__ import annotations

from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repo root = .../SupportIQ  (config.py -> core -> supportiq -> src -> backend -> root)
REPO_ROOT = Path(__file__).resolve().parents[4]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SUPPORTIQ_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "SupportIQ"
    env: Literal["development", "test", "production"] = "development"
    log_level: str = "INFO"

    database_url: str = f"sqlite:///{REPO_ROOT / 'supportiq_dev.db'}"

    data_dir: Path = REPO_ROOT / "data" / "demo"
    tenant_config_dir: Path = REPO_ROOT / "config" / "tenants"

    # When set, all date-based policy checks use this date as "today".
    # Makes evaluation reproducible. Empty -> real current date.
    reference_date: date | None = None

    # LLM provider (used from Phase 3). Grok is OpenAI-compatible.
    llm_provider: Literal["xai", "openai", "gemini", "anthropic"] = "xai"
    llm_base_url: str = "https://api.x.ai/v1"
    llm_api_key: SecretStr = Field(default=SecretStr(""))
    llm_model: str = "grok-4-1-fast-non-reasoning"
    llm_small_model: str = "grok-3-mini"

    @field_validator("reference_date", mode="before")
    @classmethod
    def _empty_date_is_none(cls, value: object) -> object:
        if value in ("", None):
            return None
        return value

    @field_validator("data_dir", "tenant_config_dir", mode="after")
    @classmethod
    def _resolve_relative_to_repo(cls, value: Path) -> Path:
        # Relative paths in .env are resolved from the repo root, so the app
        # works no matter which folder you start uvicorn from.
        return value if value.is_absolute() else (REPO_ROOT / value).resolve()

    def today(self) -> date:
        return self.reference_date or date.today()


@lru_cache
def get_settings() -> Settings:
    return Settings()
