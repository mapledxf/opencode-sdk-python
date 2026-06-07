from __future__ import annotations

from typing import Optional

from .._models import BaseModel

__all__ = [
    "GlobalHealthResponse",
    "GlobalDisposeResponse",
    "GlobalUpgradeResponse",
]


class GlobalHealthResponse(BaseModel):
    healthy: bool | None = None
    version: str | None = None


class GlobalDisposeResponse(BaseModel):
    success: bool | None = None


class GlobalUpgradeResponse(BaseModel):
    success: bool | None = None
    version: Optional[str] = None
    error: Optional[str] = None
