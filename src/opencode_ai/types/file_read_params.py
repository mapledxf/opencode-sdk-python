
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FileReadParams"]


class FileReadParams(TypedDict, total=False):
    path: Required[str]
