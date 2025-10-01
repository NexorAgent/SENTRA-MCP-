"""Custom ASGI middleware for the Sentra MCP service."""

from __future__ import annotations

import json
import time
import uuid
from datetime import datetime, timezone
from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from .logging import get_logger


class NDJSONRequestLogger(BaseHTTPMiddleware):
    """Emit one NDJSON log entry per request."""

    def __init__(self, app, *, service_name: str) -> None:
        super().__init__(app)
        self.logger = get_logger("request")
        self.service_name = service_name

    async def dispatch(self, request: Request, call_next: Callable):
        start_time = time.perf_counter()
        request_id = request.headers.get("x-request-id", str(uuid.uuid4()))
        response = await call_next(request)
        duration_ms = (time.perf_counter() - start_time) * 1000

        record = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "service": self.service_name,
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": round(duration_ms, 3),
            "client_ip": request.client.host if request.client else None,
            "user_agent": request.headers.get("user-agent"),
        }

        self.logger.info(json.dumps(record, separators=(",", ":")))
        return response
