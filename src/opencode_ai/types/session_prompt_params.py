from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .file_part_input_param import FilePartInputParam
from .text_part_input_param import TextPartInputParam

__all__ = ["SessionPromptParams", "Part"]


class ModelInput(TypedDict, total=False):
    provider_id: Required[Annotated[str, PropertyInfo(alias="providerID")]]
    model_id: Required[Annotated[str, PropertyInfo(alias="modelID")]]


class AgentPartInput(TypedDict, total=False):
    type: Required[Annotated[str, PropertyInfo(alias="type")]]
    name: Required[str]


class SubtaskPartInput(TypedDict, total=False):
    type: Required[Annotated[str, PropertyInfo(alias="type")]]
    title: Required[str]


Part: TypeAlias = Union[TextPartInputParam, FilePartInputParam, AgentPartInput, SubtaskPartInput]


class SessionPromptParams(TypedDict, total=False):
    model: Required[ModelInput]

    parts: Required[Iterable[Part]]

    message_id: Annotated[str, PropertyInfo(alias="messageID")]

    agent: str

    no_reply: Annotated[bool, PropertyInfo(alias="noReply")]

    tools: Dict[str, bool]

    format: str

    system: str

    variant: str
