from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ..._types import Query

if TYPE_CHECKING:
    pass


def _build_query(
    extra_query: Query | None,
    **kwargs: Any,
) -> Query | None:
    from ..._utils import is_given

    query = {k: v for k, v in kwargs.items() if is_given(v)}
    if extra_query:
        return {**extra_query, **query}
    if query:
        return query
    return None
