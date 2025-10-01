"""Logging utilities for the Sentra MCP service."""

from __future__ import annotations

import logging
import sys
from typing import Optional


def configure_logging(level: str = "INFO") -> logging.Logger:
    """Configure application logging for NDJSON output."""
    logger = logging.getLogger("sentra_mcp")
    if logger.handlers:
        # Avoid duplicating handlers on reload (e.g. in dev servers).
        return logger

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)
    logger.setLevel(level.upper())
    logger.propagate = False

    # Align uvicorn loggers with the same handler/level to keep NDJSON clean.
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        uvicorn_logger = logging.getLogger(name)
        uvicorn_logger.handlers = [handler]
        uvicorn_logger.setLevel(logger.level)

    return logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    base = logging.getLogger("sentra_mcp")
    return base if name is None else base.getChild(name)
