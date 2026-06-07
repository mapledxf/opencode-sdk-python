from __future__ import annotations

from typing import Any, Dict, Optional
from typing_extensions import TypedDict

__all__ = [
    "ProjectUpdateResponse",
    "ProjectIcon",
    "ProjectCommands",
    "ProjectInfo",
]


class ProjectIcon(TypedDict, total=False):
    url: Optional[str]
    override: Optional[str]
    color: Optional[str]


class ProjectCommands(TypedDict, total=False):
    start: Optional[str]


class ProjectInfo(TypedDict, total=False):
    id: str
    worktree: str
    vcs: Optional[str]
    name: Optional[str]
    icon: Optional[ProjectIcon]
    commands: Optional[ProjectCommands]
    time: Dict[str, Any]
    sandboxes: list[Any]


class ProjectUpdateResponse(ProjectInfo):
    pass
