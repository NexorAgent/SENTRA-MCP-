"""Base classes and errors for MCP tools."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping, Optional


class ToolExecutionError(RuntimeError):
    """Raised when a tool fails to execute properly."""


class Tool(ABC):
    name: str
    description: str

    @abstractmethod
    async def execute(self, payload: Optional[Mapping[str, Any]] = None) -> Any:
        """Execute the tool with an optional payload."""


ToolResult = Any
ToolPayload = Optional[Mapping[str, Any]]
