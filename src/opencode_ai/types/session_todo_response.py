from __future__ import annotations

from typing import List
from typing_extensions import TypedDict

__all__ = ["SessionTodoResponse", "TodoItem"]


class TodoItem(TypedDict):
    id: str
    title: str
    completed: bool
    message_id: str


class SessionTodoResponse(TypedDict):
    todos: List[TodoItem]
