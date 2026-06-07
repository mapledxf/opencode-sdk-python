from __future__ import annotations

from typing import Any, List

from .._models import BaseModel

__all__ = [
    "SessionPromptResponse",
    "SessionPromptAsyncResponse",
    "SessionCommandResponse",
    "SessionShellResponse",
]


class SessionPromptResponse(BaseModel):
    pass


class SessionPromptAsyncResponse(BaseModel):
    session_id: str | None = None
    message_id: str | None = None


class SessionCommandResponse(BaseModel):
    message_id: str | None = None
    parts: List[Any] | None = None


class SessionShellResponse(BaseModel):
    output: str | None = None
    exit_code: int | None = None
