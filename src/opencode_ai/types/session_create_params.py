
from __future__ import annotations

from typing import Any, Dict

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo
from .session_prompt_params import ModelInput

__all__ = ["SessionCreateParams"]


class SessionCreateParams(TypedDict, total=False):
    parent_id: Annotated[str, PropertyInfo(alias="parentID")]
    title: str
    agent: str
    model: ModelInput
    permission: Dict[str, Any]
    workspace_id: Annotated[str, PropertyInfo(alias="workspaceID")]
