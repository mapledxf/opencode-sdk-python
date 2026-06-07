from __future__ import annotations

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "QuestionOption",
    "QuestionInfo",
    "QuestionRequest",
    "QuestionRequestResponse",
    "QuestionAnswer",
    "QuestionReplied",
    "QuestionRejected",
]


class QuestionOption(BaseModel):
    label: str | None = None
    description: str | None = None


class QuestionInfo(BaseModel):
    question: str | None = None
    header: str | None = None
    options: List[QuestionOption] | None = None
    multiple: Optional[bool] = None
    custom: Optional[bool] = None


class QuestionTool(BaseModel):
    message_id: str | None = FieldInfo(alias="messageID", default=None)
    call_id: str | None = FieldInfo(alias="callID", default=None)


class QuestionRequest(BaseModel):
    id: str | None = None
    session_id: str | None = FieldInfo(alias="sessionID", default=None)
    questions: List[QuestionInfo] | None = None
    tool: Optional[QuestionTool] = None


class QuestionRequestResponse(BaseModel):
    items: List[QuestionRequest] | None = None


class QuestionAnswer(BaseModel):
    answer: List[str] | None = None


class QuestionReplied(BaseModel):
    session_id: str | None = FieldInfo(alias="sessionID", default=None)
    request_id: str | None = FieldInfo(alias="requestID", default=None)
    answers: List[QuestionAnswer] | None = None


class QuestionRejected(BaseModel):
    session_id: str | None = FieldInfo(alias="sessionID", default=None)
    request_id: str | None = FieldInfo(alias="requestID", default=None)
