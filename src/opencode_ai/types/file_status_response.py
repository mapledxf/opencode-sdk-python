
from typing import List
from typing_extensions import TypeAlias

from .file import File

__all__ = ["FileStatusResponse"]

FileStatusResponse: TypeAlias = List[File]
