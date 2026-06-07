from __future__ import annotations

from .._models import BaseModel

__all__ = ["SessionDeleteMessageResponse"]


class SessionDeleteMessageResponse(BaseModel):
    success: bool | None = None
