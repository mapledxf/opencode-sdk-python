from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .file_part_input_param import FilePartInputParam
from .session_prompt_params import AgentPartInput, SubtaskPartInput
from .text_part_input_param import TextPartInputParam

__all__ = ["Prompt", "PromptInput"]


class PromptInput(TypedDict, total=False):
    parts: Required[Iterable[Union[TextPartInputParam, FilePartInputParam, AgentPartInput, SubtaskPartInput]]]
    model: str
    message_id: Annotated[str, PropertyInfo(alias="messageID")]
    agent: str
    no_reply: Annotated[bool, PropertyInfo(alias="noReply")]
    tools: Dict[str, bool]
    format: str
    system: str
    variant: str


Prompt = PromptInput
