
from .._models import BaseModel

__all__ = ["FilePartSourceText"]


class FilePartSourceText(BaseModel):
    end: int

    start: int

    value: str
