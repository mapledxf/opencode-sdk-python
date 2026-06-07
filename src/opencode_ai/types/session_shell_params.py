from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .session_prompt_params import ModelInput

__all__ = ["SessionShellParams"]


class SessionShellParams(TypedDict, total=False):
    command: Required[str]

    agent: str

    model: ModelInput

    message_id: Annotated[str, PropertyInfo(alias="messageID")]
