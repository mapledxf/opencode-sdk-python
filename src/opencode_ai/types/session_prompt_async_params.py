from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .file_part_input_param import FilePartInputParam
from .session_prompt_params import ModelInput, AgentPartInput, SubtaskPartInput
from .text_part_input_param import TextPartInputParam

__all__ = ["SessionPromptAsyncParams", "Part"]

Part: TypeAlias = Union[TextPartInputParam, FilePartInputParam, AgentPartInput, SubtaskPartInput]


class SessionPromptAsyncParams(TypedDict, total=False):
    model: Required[ModelInput]

    parts: Required[Iterable[Part]]

    message_id: Annotated[str, PropertyInfo(alias="messageID")]

    agent: str

    no_reply: Annotated[bool, PropertyInfo(alias="noReply")]

    tools: Dict[str, bool]

    format: str

    system: str

    variant: str
