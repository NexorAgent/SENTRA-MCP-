"""Ping tool for quick connectivity checks."""

from __future__ import annotations

from typing import Mapping, Optional

from .base import Tool, ToolPayload, ToolResult
from .registry import get_registry


class PingTool(Tool):
    name = "ping"
    description = "Responds with a static pong or echoes provided data."

    async def execute(self, payload: Optional[Mapping[str, object]] = None) -> ToolResult:
        message = None
        if payload:
            message = payload.get("message")
        return {"message": message or "pong"}


get_registry().register(PingTool())
