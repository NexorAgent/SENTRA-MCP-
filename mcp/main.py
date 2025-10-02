"""FastAPI application wrapping the Sentra MCP SSE server."""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP

from .config import get_settings

settings = get_settings()

mcp_server = FastMCP(
    name=settings.service_name,
    instructions=settings.instructions,
    host=settings.host,
    port=settings.port,
    sse_path=settings.sse_path,
    message_path=settings.message_path,
    log_level=settings.log_level.upper(),
    debug=settings.debug,
)


@mcp_server.tool(name="ping", description="Responds with a pong message.")
async def ping() -> dict[str, str]:
    return {"message": "pong"}


@mcp_server.tool(name="time", description="Returns the current UTC timestamp.")
async def current_time() -> dict[str, str]:
    return {"utc": datetime.now(timezone.utc).isoformat()}


app = FastAPI(title=settings.service_name, version="0.2.0")
app.state.mcp_server = mcp_server


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


sse_app = mcp_server.sse_app()

for route in sse_app.routes:
    app.router.routes.append(route)

for middleware in sse_app.user_middleware:
    app.add_middleware(middleware.middleware_class, **middleware.options)
