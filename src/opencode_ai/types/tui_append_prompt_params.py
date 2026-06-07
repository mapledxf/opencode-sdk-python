
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TuiAppendPromptParams"]


class TuiAppendPromptParams(TypedDict, total=False):
    text: Required[str]
