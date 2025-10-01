"""Application configuration helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache
from typing import List, Optional

from dotenv import load_dotenv


load_dotenv()


@dataclass
class Settings:
    """Runtime configuration loaded from the environment."""

    app_name: str = field(default="sentra-mcp")
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    auth_token: Optional[str] = field(default_factory=lambda: os.getenv("MCP_AUTH_TOKEN"))
    allowed_origins: List[str] = field(
        default_factory=lambda: _parse_csv(os.getenv("ALLOWED_ORIGINS", "*"))
    )


def _parse_csv(raw: str) -> List[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
