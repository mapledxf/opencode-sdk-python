
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FindTextParams"]


class FindTextParams(TypedDict, total=False):
    pattern: Required[str]
