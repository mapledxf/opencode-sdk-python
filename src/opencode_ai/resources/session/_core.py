from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict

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
from ...types.session_status_response import SessionStatusResponse

if TYPE_CHECKING:
    from ._control import SessionControlResource, AsyncSessionControlResource
    from ._session import SessionItemResource, AsyncSessionItemResource
    from ._messages import SessionMessagesResource, AsyncSessionMessagesResource
    from ._execution import SessionExecutionResource, AsyncSessionExecutionResource
    from ._lifecycle import SessionLifecycleResource, AsyncSessionLifecycleResource

__all__ = [
    "SessionResource",
    "AsyncSessionResource",
]


class SessionResource(SyncAPIResource):
    session: "SessionItemResource"
    messages: "SessionMessagesResource"
    execution: "SessionExecutionResource"
    control: "SessionControlResource"
    lifecycle: "SessionLifecycleResource"

    def __init__(
        self,
        client: Any,
        session: "SessionItemResource | None" = None,
        messages: "SessionMessagesResource | None" = None,
        execution: "SessionExecutionResource | None" = None,
        control: "SessionControlResource | None" = None,
        lifecycle: "SessionLifecycleResource | None" = None,
    ) -> None:
        super().__init__(client)
        self.session = session  # type: ignore[assignment]
        self.messages = messages  # type: ignore[assignment]
        self.execution = execution  # type: ignore[assignment]
        self.control = control  # type: ignore[assignment]
        self.lifecycle = lifecycle  # type: ignore[assignment]

    @cached_property
    def with_raw_response(self) -> SessionResourceWithRawResponse:
        return SessionResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SessionResourceWithStreamingResponse:
        return SessionResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        parent_id: str | NotGiven = NOT_GIVEN,
        title: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        model: Any = NOT_GIVEN,
        permission: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        workspace_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types.session_create_params import SessionCreateParams

        return self._post(
            "/session",
            body=maybe_transform(
                {
                    "parent_id": parent_id,
                    "title": title,
                    "agent": agent,
                    "model": model,
                    "permission": permission,
                    "workspace_id": workspace_id,
                },
                SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        scope: str | NotGiven = NOT_GIVEN,
        path: str | NotGiven = NOT_GIVEN,
        roots: bool | NotGiven = NOT_GIVEN,
        start: int | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionListResponse:
        return self._get(
            "/session",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    scope=scope,
                    path=path,
                    roots=roots,
                    start=start,
                    search=search,
                    limit=limit,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionListResponse,
        )

    def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionStatusResponse:
        return self._get(
            "/session/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionStatusResponse,
        )


class AsyncSessionResource(AsyncAPIResource):
    session: "AsyncSessionItemResource"
    messages: "AsyncSessionMessagesResource"
    execution: "AsyncSessionExecutionResource"
    control: "AsyncSessionControlResource"
    lifecycle: "AsyncSessionLifecycleResource"

    def __init__(
        self,
        client: Any,
        session: "AsyncSessionItemResource | None" = None,
        messages: "AsyncSessionMessagesResource | None" = None,
        execution: "AsyncSessionExecutionResource | None" = None,
        control: "AsyncSessionControlResource | None" = None,
        lifecycle: "AsyncSessionLifecycleResource | None" = None,
    ) -> None:
        super().__init__(client)
        self.session = session  # type: ignore[assignment]
        self.messages = messages  # type: ignore[assignment]
        self.execution = execution  # type: ignore[assignment]
        self.control = control  # type: ignore[assignment]
        self.lifecycle = lifecycle  # type: ignore[assignment]

    @cached_property
    def with_raw_response(self) -> AsyncSessionResourceWithRawResponse:
        return AsyncSessionResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSessionResourceWithStreamingResponse:
        return AsyncSessionResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        parent_id: str | NotGiven = NOT_GIVEN,
        title: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        model: Any = NOT_GIVEN,
        permission: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        workspace_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types.session_create_params import SessionCreateParams

        return await self._post(
            "/session",
            body=await async_maybe_transform(
                {
                    "parent_id": parent_id,
                    "title": title,
                    "agent": agent,
                    "model": model,
                    "permission": permission,
                    "workspace_id": workspace_id,
                },
                SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        scope: str | NotGiven = NOT_GIVEN,
        path: str | NotGiven = NOT_GIVEN,
        roots: bool | NotGiven = NOT_GIVEN,
        start: int | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionListResponse:
        return await self._get(
            "/session",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    scope=scope,
                    path=path,
                    roots=roots,
                    start=start,
                    search=search,
                    limit=limit,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionListResponse,
        )

    async def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionStatusResponse:
        return await self._get(
            "/session/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionStatusResponse,
        )


class SessionResourceWithRawResponse:
    def __init__(self, session: SessionResource) -> None:
        self._session = session

        self.create = to_raw_response_wrapper(session.create)
        self.list = to_raw_response_wrapper(session.list)
        self.status = to_raw_response_wrapper(session.status)


class AsyncSessionResourceWithRawResponse:
    def __init__(self, session: AsyncSessionResource) -> None:
        self._session = session

        self.create = async_to_raw_response_wrapper(session.create)
        self.list = async_to_raw_response_wrapper(session.list)
        self.status = async_to_raw_response_wrapper(session.status)


class SessionResourceWithStreamingResponse:
    def __init__(self, session: SessionResource) -> None:
        self._session = session


class AsyncSessionResourceWithStreamingResponse:
    def __init__(self, session: AsyncSessionResource) -> None:
        self._session = session
