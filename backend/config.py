"""Application configuration loaded from environment variables and .env."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from urllib.parse import urlparse

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1"}


class Settings(BaseSettings):
    """Runtime settings for offline LLM inference, RAG, and API services."""

    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    ollama_base_url: str = Field(default="http://127.0.0.1:11434")
    ollama_model: str = Field(default="qwen2.5:1.5b")
    ollama_timeout_seconds: float = Field(default=120.0)

    embedding_model: str = Field(default="BAAI/bge-small-en-v1.5")
    chroma_persist_dir: str = Field(default="embeddings/chroma_db")

    api_host: str = Field(default="127.0.0.1")
    api_port: int = Field(default=8000)
    local_api_key: str = Field(default="change-this-local-dev-key")

    wazuh_api_url: str = Field(default="")
    wazuh_api_user: str = Field(default="")
    wazuh_api_password: str = Field(default="")
    wazuh_verify_ssl: bool = Field(default=True)

    def is_ollama_local(self) -> bool:
        """Return True if the configured Ollama URL targets the local host."""
        parsed = urlparse(self.ollama_base_url)
        return (parsed.hostname or "").lower() in LOCAL_HOSTS

    def resolve_path(self, relative_or_abs: str) -> Path:
        """Resolve a path relative to the project root."""
        candidate = Path(relative_or_abs)
        if candidate.is_absolute():
            return candidate
        return PROJECT_ROOT / candidate


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
