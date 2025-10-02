"""Sentra MCP package."""

from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)

from .main import app

__all__ = ["app"]
