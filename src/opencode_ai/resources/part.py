from __future__ import annotations

from typing import Any, Dict
from typing_extensions import TypedDict

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options

__all__ = [
    "PartResource",
    "AsyncPartResource",
]


def _build_query(
    extra_query: Query | None,
    **kwargs: Any,
) -> Query | None:
    query = {k: v for k, v in kwargs.items() if is_given(v)}
    if extra_query:
        return {**extra_query, **query}
    if query:
        return query
    return None


class PartResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PartResourceWithRawResponse:
        return PartResourceWithRawResponse(self)

    def delete(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        if not part_id:
            raise ValueError(f"Expected a non-empty value for `part_id` but received {part_id!r}")
        return self._delete(
            f"/session/{session_id}/message/{message_id}/part/{part_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def update(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        part: Dict[str, Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        if not part_id:
            raise ValueError(f"Expected a non-empty value for `part_id` but received {part_id!r}")
        return self._patch(
            f"/session/{session_id}/message/{message_id}/part/{part_id}",
            body=maybe_transform({"part": part}, PartUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class AsyncPartResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPartResourceWithRawResponse:
        return AsyncPartResourceWithRawResponse(self)

    async def delete(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        if not part_id:
            raise ValueError(f"Expected a non-empty value for `part_id` but received {part_id!r}")
        return await self._delete(
            f"/session/{session_id}/message/{message_id}/part/{part_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def update(
        self,
        session_id: str,
        message_id: str,
        part_id: str,
        *,
        part: Dict[str, Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        if not part_id:
            raise ValueError(f"Expected a non-empty value for `part_id` but received {part_id!r}")
        return await self._patch(
            f"/session/{session_id}/message/{message_id}/part/{part_id}",
            body=await async_maybe_transform({"part": part}, PartUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class PartResourceWithRawResponse:
    def __init__(self, part: PartResource) -> None:
        self._part = part

        self.delete = to_raw_response_wrapper(part.delete)
        self.update = to_raw_response_wrapper(part.update)


class AsyncPartResourceWithRawResponse:
    def __init__(self, part: AsyncPartResource) -> None:
        self._part = part

        self.delete = async_to_raw_response_wrapper(part.delete)
        self.update = async_to_raw_response_wrapper(part.update)


from typing import Any, Dict, TypedDict


class PartUpdateParams(TypedDict, total=False):
    part: Dict[str, Any]
