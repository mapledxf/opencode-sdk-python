
from typing import Any, List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["Agent", "AgentModel", "PermissionAction", "PermissionRule"]


class PermissionAction(BaseModel):
    permission: str

    pattern: str

    action: str


class PermissionRule(BaseModel):
    permission: str

    pattern: str

    action: str


class AgentModel(BaseModel):
    model_id: str = FieldInfo(alias="modelID")

    provider_id: str = FieldInfo(alias="providerID")


class Agent(BaseModel):
    name: str

    description: Optional[str] = None

    mode: str

    native: Optional[bool] = None

    hidden: Optional[bool] = None

    top_p: Optional[float] = FieldInfo(default=None, alias="topP")

    temperature: Optional[float] = None

    color: Optional[str] = None

    permission: List[PermissionRule] = []

    model: Optional[AgentModel] = None

    variant: Optional[str] = None

    prompt: Optional[str] = None

    options: Optional[dict[str, Any]] = None

    steps: Optional[int] = None
