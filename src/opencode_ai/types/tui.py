from __future__ import annotations

from typing_extensions import TypedDict

__all__ = [
    "TuiSelectSessionResponse",
]


class TuiSelectSessionResponse(TypedDict, total=False):
    success: bool
