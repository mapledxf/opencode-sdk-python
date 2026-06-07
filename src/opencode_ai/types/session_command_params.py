from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Required, Annotated, TypedDict, TypeAlias

from .._utils import PropertyInfo

__all__ = ["SessionCommandParams", "CommandPart"]


class FilePartInputForCommand(TypedDict, total=False):
    id: str
    type: Required[Annotated[str, PropertyInfo(form="constant", expected="file")]]
    mime: Required[str]
    filename: str
    url: Required[str]
    source: "FilePartSource"


class FilePartSource(TypedDict, total=False):
    start: int
    end: int
    text: str


CommandPart: TypeAlias = Union[FilePartInputForCommand]


class SessionCommandParams(TypedDict, total=False):
    command: Required[str]

    arguments: str

    agent: str

    model: str

    variant: str

    message_id: Annotated[str, PropertyInfo(alias="messageID")]

    parts: Iterable[CommandPart]
