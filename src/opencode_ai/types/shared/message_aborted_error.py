
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["MessageAbortedError"]


class MessageAbortedError(BaseModel):
    data: object

    name: Literal["MessageAbortedError"]
