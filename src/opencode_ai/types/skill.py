

from .._models import BaseModel

__all__ = ["Skill"]


class Skill(BaseModel):
    name: str

    description: str

    location: str

    content: str
