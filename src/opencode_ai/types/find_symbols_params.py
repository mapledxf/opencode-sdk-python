
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FindSymbolsParams"]


class FindSymbolsParams(TypedDict, total=False):
    query: Required[str]
