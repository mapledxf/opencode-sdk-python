
from typing import List
from typing_extensions import TypeAlias

from .mode import Mode

__all__ = ["AppModesResponse"]

AppModesResponse: TypeAlias = List[Mode]
