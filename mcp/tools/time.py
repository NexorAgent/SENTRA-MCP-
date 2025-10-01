"""Time tool returning the current UTC timestamp."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Mapping, Optional

from .base import Tool, ToolPayload, ToolResult
from .registry import get_registry


class TimeTool(Tool):
    name = "time"
    description = "Returns the current UTC timestamp."

    async def execute(self, payload: Optional[Mapping[str, object]] = None) -> ToolResult:
        return {"utc": datetime.now(timezone.utc).isoformat()}


get_registry().register(TimeTool())
