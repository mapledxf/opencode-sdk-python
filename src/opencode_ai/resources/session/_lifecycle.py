from __future__ import annotations

from typing import TYPE_CHECKING

import httpx

from ._base import _build_query
from ..._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.session import Session
from ...types.session_list_response import SessionListResponse
from ...types.session_todo_response import SessionTodoResponse
from ...types.session_summarize_response import SessionSummarizeResponse

if TYPE_CHECKING:
    from ._core import SessionResource, AsyncSessionResource

__all__ = [
    "SessionLifecycleResource",
    "AsyncSessionLifecycleResource",
]


class SessionLifecycleResource(SyncAPIResource):
    def __init__(self, session: "SessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> SessionLifecycleResourceWithRawResponse:
        return SessionLifecycleResourceWithRawResponse(self)

    def fork(
        self,
        session_id: str,
        *,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types import session_fork_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/fork",
            body=maybe_transform(
                {
                    "message_id": message_id,
                },
                session_fork_params.SessionForkParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def summarize(
        self,
        session_id: str,
        *,
        provider_id: str | NotGiven = NOT_GIVEN,
        model_id: str | NotGiven = NOT_GIVEN,
        auto: bool | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionSummarizeResponse:
        from ...types import session_summarize_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/summarize",
            body=maybe_transform(
                {
                    "provider_id": provider_id,
                    "model_id": model_id,
                    "auto": auto,
                },
                session_summarize_params.SessionSummarizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionSummarizeResponse,
        )

    def children(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionListResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._get(
            f"/session/{session_id}/children",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionListResponse,
        )

    def todo(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionTodoResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._get(
            f"/session/{session_id}/todo",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionTodoResponse,
        )


class AsyncSessionLifecycleResource(AsyncAPIResource):
    def __init__(self, session: "AsyncSessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> AsyncSessionLifecycleResourceWithRawResponse:
        return AsyncSessionLifecycleResourceWithRawResponse(self)

    async def fork(
        self,
        session_id: str,
        *,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types import session_fork_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/fork",
            body=await async_maybe_transform(
                {
                    "message_id": message_id,
                },
                session_fork_params.SessionForkParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def summarize(
        self,
        session_id: str,
        *,
        provider_id: str | NotGiven = NOT_GIVEN,
        model_id: str | NotGiven = NOT_GIVEN,
        auto: bool | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionSummarizeResponse:
        from ...types import session_summarize_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/summarize",
            body=await async_maybe_transform(
                {
                    "provider_id": provider_id,
                    "model_id": model_id,
                    "auto": auto,
                },
                session_summarize_params.SessionSummarizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionSummarizeResponse,
        )

    async def children(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionListResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._get(
            f"/session/{session_id}/children",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionListResponse,
        )

    async def todo(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionTodoResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._get(
            f"/session/{session_id}/todo",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionTodoResponse,
        )


class SessionLifecycleResourceWithRawResponse:
    def __init__(self, lifecycle: SessionLifecycleResource) -> None:
        self._lifecycle = lifecycle

        self.fork = to_raw_response_wrapper(lifecycle.fork)
        self.summarize = to_raw_response_wrapper(lifecycle.summarize)
        self.children = to_raw_response_wrapper(lifecycle.children)
        self.todo = to_raw_response_wrapper(lifecycle.todo)


class AsyncSessionLifecycleResourceWithRawResponse:
    def __init__(self, lifecycle: AsyncSessionLifecycleResource) -> None:
        self._lifecycle = lifecycle

        self.fork = async_to_raw_response_wrapper(lifecycle.fork)
        self.summarize = async_to_raw_response_wrapper(lifecycle.summarize)
        self.children = async_to_raw_response_wrapper(lifecycle.children)
        self.todo = async_to_raw_response_wrapper(lifecycle.todo)
