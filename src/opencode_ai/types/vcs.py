from __future__ import annotations

from typing import List, Literal, Optional

from .._models import BaseModel

__all__ = [
    "VcsInfo",
    "VcsStatusResponse",
    "VcsFileStatus",
    "VcsDiffResponse",
    "VcsFileDiff",
    "VcsApplyResponse",
    "VcsDiffRawResponse",
]


class VcsInfo(BaseModel):
    branch: Optional[str] = None
    default_branch: Optional[str] = None


class VcsFileStatus(BaseModel):
    file: str | None = None
    additions: int | None = None
    deletions: int | None = None
    status: Literal["added", "deleted", "modified"] | None = None


class VcsStatusResponse(BaseModel):
    items: List[VcsFileStatus] | None = None


class VcsFileDiff(BaseModel):
    file: str | None = None
    patch: Optional[str] = None
    additions: int | None = None
    deletions: int | None = None
    status: Optional[Literal["added", "deleted", "modified"]] = None


class VcsDiffResponse(BaseModel):
    items: List[VcsFileDiff] | None = None


class VcsApplyResponse(BaseModel):
    applied: bool | None = None


class VcsDiffRawResponse(BaseModel):
    content: str | None = None
