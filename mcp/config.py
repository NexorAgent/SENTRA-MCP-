"""Application configuration helpers for the Sentra MCP server."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _env_path(name: str, default: str) -> str:
    raw = os.getenv(name, default).strip() or default
    if not raw.startswith("/"):
        raw = f"/{raw}"
    return raw


@dataclass
class Settings:
    """Runtime configuration for the MCP FastAPI server."""

    service_name: str = field(default_factory=lambda: os.getenv("SERVICE_NAME", "sentra-mcp"))
    instructions: str = field(
        default_factory=lambda: os.getenv(
            "MCP_INSTRUCTIONS",
            "Minimal Sentra MCP server exposing ping and time tools.",
        )
    )
    host: str = field(default_factory=lambda: os.getenv("HOST", "0.0.0.0"))
    port: int = field(default_factory=lambda: int(os.getenv("PORT", "8400")))
    sse_path: str = field(default_factory=lambda: _env_path("SSE_PATH", "/sse"))
    message_path: str = field(
        default_factory=lambda: _env_path("MESSAGE_PATH", os.getenv("SSE_PATH", "/sse"))
    )
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    debug: bool = field(default_factory=lambda: _env_bool("DEBUG", False))


@lru_cache
def get_settings() -> Settings:
    return Settings()
