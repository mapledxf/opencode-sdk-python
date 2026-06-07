from __future__ import annotations

from typing import Any, Dict, List
from typing_extensions import TypedDict

__all__ = [
    "ProviderV2Info",
    "ProviderV2ListResponse",
]


class ProviderV2Info(TypedDict, total=False):
    id: str
    name: str
    enabled: bool
    env: List[str]
    endpoint: Dict[str, Any]
    options: Dict[str, Any]


class ProviderV2ListResponse(TypedDict, total=False):
    items: List[ProviderV2Info]
