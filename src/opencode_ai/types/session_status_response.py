from __future__ import annotations

from typing import List
from typing_extensions import TypedDict

__all__ = ["SessionStatusResponse", "SessionStatusItem"]


class SessionStatusItem(TypedDict):
    id: str
    status: str
    directory: str
    workspace: str


class SessionStatusResponse(TypedDict):
    sessions: List[SessionStatusItem]
