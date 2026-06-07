
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ToolStatePending"]


class ToolStatePending(BaseModel):
    status: Literal["pending"]
