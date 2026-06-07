
from __future__ import annotations

from typing import Any, Dict

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SessionUpdateParams"]


class SessionUpdateParams(TypedDict, total=False):
    title: str
    permission: Dict[str, Any]
    time: Dict[str, Any]
