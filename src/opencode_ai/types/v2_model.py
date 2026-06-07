from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional
from typing_extensions import TypedDict

__all__ = [
    "ModelV2Info",
    "ModelV2ListResponse",
    "ModelEndpoint",
    "ModelVariant",
]


class ModelEndpoint(TypedDict, total=False):
    type: Literal["unknown"]


class ModelV2Info(TypedDict, total=False):
    id: str
    apiID: str
    providerID: str
    family: Optional[str]
    name: str
    endpoint: ModelEndpoint
    capabilities: Dict[str, Any]
    options: Dict[str, Any]
    variants: List[Dict[str, Any]]
    time: Dict[str, int]
    cost: List[Dict[str, Any]]
    status: Literal["alpha", "beta", "deprecated", "active"]
    enabled: bool
    limit: Dict[str, Any]


class ModelV2ListResponse(TypedDict, total=False):
    items: List[ModelV2Info]
