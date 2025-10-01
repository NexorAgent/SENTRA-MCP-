"""FastAPI application exposing the Sentra MCP interface."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from .config import Settings, get_settings
from .logging import configure_logging
from .middleware import NDJSONRequestLogger
from .tools import get_registry
from .tools.base import ToolExecutionError

security = HTTPBearer(auto_error=False)


class ToolInfo(BaseModel):
    name: str
    description: str


class ToolExecutionRequest(BaseModel):
    name: str
    payload: Optional[Dict[str, Any]] = None


class ToolExecutionResponse(BaseModel):
    name: str
    result: Any


async def verify_bearer_token(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    settings: Settings = Depends(get_settings),
) -> None:
    """Authorize the request when a bearer token is configured."""
    if not settings.auth_token:
        return

    if not credentials or credentials.credentials != settings.auth_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing bearer token.",
        )


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(title=settings.app_name, version="0.1.0")

    if settings.allowed_origins != ["*"]:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.allowed_origins,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    app.add_middleware(NDJSONRequestLogger, service_name=settings.app_name)

    registry = get_registry()

    @app.get("/health")
    async def health() -> Dict[str, Any]:
        return {
            "status": "ok",
            "service": settings.app_name,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    @app.get("/tools", response_model=List[ToolInfo], dependencies=[Depends(verify_bearer_token)])
    async def list_tools() -> List[Dict[str, str]]:
        return registry.list()

    @app.post(
        "/tools/execute",
        response_model=ToolExecutionResponse,
        dependencies=[Depends(verify_bearer_token)],
    )
    async def execute_tool(payload: ToolExecutionRequest) -> ToolExecutionResponse:
        try:
            result = await registry.execute(payload.name, payload.payload)
        except ToolExecutionError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        return ToolExecutionResponse(name=payload.name, result=result)

    return app


app = create_app()
