"""Tool registry public interface."""

from __future__ import annotations

# Import tool modules so they register themselves on import.
from . import ping, time  # noqa: F401
from .registry import get_registry

__all__ = ["get_registry"]
