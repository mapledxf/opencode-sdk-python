from __future__ import annotations

from typing import Any, Dict, List

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "SyncEvent",
    "SyncEventListResponse",
    "SyncStartResponse",
    "SyncReplayResponse",
    "SyncStealResponse",
]


class SyncEvent(BaseModel):
    id: str | None = None
    aggregate_id: str | None = FieldInfo(alias="aggregateID", default=None)
    seq: int | None = None
    type: str | None = None
    data: Dict[str, Any] | None = None


class SyncEventListResponse(BaseModel):
    items: List[SyncEvent] | None = None


class SyncStartResponse(BaseModel):
    success: bool | None = None


class SyncReplayResponse(BaseModel):
    success: bool | None = None


class SyncStealResponse(BaseModel):
    success: bool | None = None
