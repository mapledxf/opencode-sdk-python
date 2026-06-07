from __future__ import annotations

from typing import List

from .._models import BaseModel

__all__ = ["SessionDiffResponse", "FileDiff"]


class FileDiff(BaseModel):
    path: str | None = None
    additions: int | None = None
    deletions: int | None = None


class SessionDiffResponse(BaseModel):
    diffs: List[FileDiff] | None = None
