from __future__ import annotations

from typing import Any, List

from .._models import BaseModel

__all__ = ["SessionMessageResponse"]


class SessionMessageResponse(BaseModel):
    id: str | None = None
    session_id: str | None = None
    parts: List[Any] | None = None
    role: str | None = None
