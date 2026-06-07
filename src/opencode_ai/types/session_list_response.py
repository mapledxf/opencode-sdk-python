
from typing import List
from typing_extensions import TypeAlias

from .session import Session

__all__ = ["SessionListResponse"]

SessionListResponse: TypeAlias = List[Session]
