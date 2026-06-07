
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["FileReadResponse"]


class FileReadResponse(BaseModel):
    content: str

    type: Literal["raw", "patch"]
