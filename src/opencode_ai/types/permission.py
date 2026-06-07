from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional
from typing_extensions import TypedDict

__all__ = [
    "PermissionRequest",
    "PermissionRule",
    "PermissionRuleset",
    "PermissionAction",
    "PermissionTool",
    "PermissionRequestResponse",
]


class PermissionTool(TypedDict, total=False):
    messageID: str
    callID: str


class PermissionRequest(TypedDict, total=False):
    id: str
    sessionID: str
    permission: str
    patterns: List[str]
    metadata: Dict[str, Any]
    always: List[str]
    tool: Optional[PermissionTool]


class PermissionRule(TypedDict, total=False):
    permission: str
    pattern: str
    action: Literal["allow", "deny", "ask"]


PermissionRuleset = List[PermissionRule]
PermissionAction = Literal["allow", "deny", "ask"]


class PermissionRequestResponse(TypedDict, total=False):
    items: List[PermissionRequest]
