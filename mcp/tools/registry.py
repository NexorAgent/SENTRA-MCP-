"""Tool registry utilities."""

from __future__ import annotations

from typing import Dict, Iterable, List, Mapping, Optional

from .base import Tool, ToolExecutionError, ToolPayload, ToolResult


class ToolRegistry:
    """Keeps track of available tool instances."""

    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def list(self) -> List[Mapping[str, str]]:
        return [
            {"name": tool.name, "description": tool.description}
            for tool in sorted(self._tools.values(), key=lambda t: t.name)
        ]

    async def execute(self, name: str, payload: ToolPayload = None) -> ToolResult:
        tool = self._tools.get(name)
        if not tool:
            raise ToolExecutionError(f"No tool registered with name '{name}'")
        return await tool.execute(payload)


registry = ToolRegistry()


def get_registry() -> ToolRegistry:
    return registry
