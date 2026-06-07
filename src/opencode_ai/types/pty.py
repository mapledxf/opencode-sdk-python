from __future__ import annotations

from typing import List, Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "PtyShell",
    "PtyShellsResponse",
    "PtyConnectTokenResponse",
    "PtyInfo",
]


class PtyShell(BaseModel):
    name: str | None = None
    command: str | None = None
    args: List[str] | None = None
    env: List[str] | None = None


class PtyShellsResponse(BaseModel):
    items: List[PtyShell] | None = None


class PtyConnectTokenResponse(BaseModel):
    ticket: str | None = None
    expires_at: int | None = FieldInfo(alias="expiresAt", default=None)


class PtyInfo(BaseModel):
    id: str | None = None
    title: str | None = None
    command: str | None = None
    args: List[str] | None = None
    cwd: str | None = None
    status: Literal["running", "exited"] | None = None
    pid: int | None = None
