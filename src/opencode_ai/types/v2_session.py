from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "V2SessionListResponse",
    "V2SessionInfo",
    "V2SessionMessagesResponse",
    "V2SessionMessage",
]


class ModelInfo(BaseModel):
    id: str | None = None
    provider_id: str | None = FieldInfo(alias="providerID", default=None)
    variant: str | None = None


class TokensInfo(BaseModel):
    input: int | None = None
    output: int | None = None
    reasoning: int | None = None
    cache: Dict[str, int] | None = None


class TimeInfo(BaseModel):
    created: int | None = None
    updated: int | None = None
    archived: Optional[int] = None


class V2SessionInfo(BaseModel):
    id: str | None = None
    parent_id: Optional[str] = FieldInfo(alias="parentID", default=None)
    project_id: str | None = FieldInfo(alias="projectID", default=None)
    workspace_id: Optional[str] = FieldInfo(alias="workspaceID", default=None)
    path: Optional[str] = None
    agent: Optional[str] = None
    model: Optional[ModelInfo] = None
    cost: float | None = None
    tokens: Optional[TokensInfo] = None
    time: Optional[TimeInfo] = None
    title: str | None = None


class V2SessionListResponse(BaseModel):
    items: List[V2SessionInfo] | None = None
    cursor: Dict[str, Optional[str]] | None = None


class V2SessionMessage(BaseModel):
    id: str | None = None
    session_id: str | None = FieldInfo(alias="sessionID", default=None)
    type: str | None = None


class V2SessionMessagesResponse(BaseModel):
    items: List[V2SessionMessage] | None = None
    cursor: Dict[str, Optional[str]] | None = None
