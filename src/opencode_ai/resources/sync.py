from __future__ import annotations

from typing import Any, Dict, List
from typing_extensions import TypedDict

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from ..types.sync import (
    SyncEvent,
    SyncStartResponse,
    SyncStealResponse,
    SyncReplayResponse,
    SyncEventListResponse,
)
from .._base_client import make_request_options

__all__ = [
    "SyncResource",
    "AsyncSyncResource",
    "SyncHistoryResource",
    "AsyncSyncHistoryResource",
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


class SyncHistoryResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SyncHistoryResourceWithRawResponse:
        return SyncHistoryResourceWithRawResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body: Dict[str, int] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncEventListResponse:
        return self._post(
            "/sync/history",
            body=maybe_transform({"body": body}, SyncHistoryListParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncEventListResponse,
        )


class AsyncSyncHistoryResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSyncHistoryResourceWithRawResponse:
        return AsyncSyncHistoryResourceWithRawResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body: Dict[str, int] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncEventListResponse:
        return await self._post(
            "/sync/history",
            body=await async_maybe_transform({"body": body}, SyncHistoryListParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncEventListResponse,
        )


class SyncHistoryResourceWithRawResponse:
    def __init__(self, history: SyncHistoryResource) -> None:
        self._history = history

        self.list = to_raw_response_wrapper(history.list)


class AsyncSyncHistoryResourceWithRawResponse:
    def __init__(self, history: AsyncSyncHistoryResource) -> None:
        self._history = history

        self.list = async_to_raw_response_wrapper(history.list)


class SyncResource(SyncAPIResource):
    history: SyncHistoryResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.history = SyncHistoryResource(client)

    @cached_property
    def with_raw_response(self) -> SyncResourceWithRawResponse:
        return SyncResourceWithRawResponse(self)

    def start(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncStartResponse:
        return self._post(
            "/sync/start",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncStartResponse,
        )

    def replay(
        self,
        *,
        query_directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body_directory: str | NotGiven = NOT_GIVEN,
        events: List[SyncEvent] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncReplayResponse:
        return self._post(
            "/sync/replay",
            body=maybe_transform(
                {
                    "directory": body_directory,
                    "events": events,
                },
                SyncReplayParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=query_directory,
                    workspace=workspace,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncReplayResponse,
        )

    def steal(
        self,
        *,
        session_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncStealResponse:
        return self._post(
            "/sync/steal",
            body=maybe_transform({"sessionID": session_id}, SyncStealParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncStealResponse,
        )


class AsyncSyncResource(AsyncAPIResource):
    history: AsyncSyncHistoryResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.history = AsyncSyncHistoryResource(client)

    @cached_property
    def with_raw_response(self) -> AsyncSyncResourceWithRawResponse:
        return AsyncSyncResourceWithRawResponse(self)

    async def start(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncStartResponse:
        return await self._post(
            "/sync/start",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncStartResponse,
        )

    async def replay(
        self,
        *,
        query_directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body_directory: str | NotGiven = NOT_GIVEN,
        events: List[SyncEvent] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncReplayResponse:
        return await self._post(
            "/sync/replay",
            body=await async_maybe_transform(
                {
                    "directory": body_directory,
                    "events": events,
                },
                SyncReplayParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=query_directory,
                    workspace=workspace,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncReplayResponse,
        )

    async def steal(
        self,
        *,
        session_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> SyncStealResponse:
        return await self._post(
            "/sync/steal",
            body=await async_maybe_transform({"sessionID": session_id}, SyncStealParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SyncStealResponse,
        )


class SyncResourceWithRawResponse:
    def __init__(self, sync: SyncResource) -> None:
        self._sync = sync
        self.history = SyncHistoryResourceWithRawResponse(sync.history)

        self.start = to_raw_response_wrapper(sync.start)
        self.replay = to_raw_response_wrapper(sync.replay)
        self.steal = to_raw_response_wrapper(sync.steal)


class AsyncSyncResourceWithRawResponse:
    def __init__(self, sync: AsyncSyncResource) -> None:
        self._sync = sync
        self.history = AsyncSyncHistoryResourceWithRawResponse(sync.history)

        self.start = async_to_raw_response_wrapper(sync.start)
        self.replay = async_to_raw_response_wrapper(sync.replay)
        self.steal = async_to_raw_response_wrapper(sync.steal)


from typing import Any, Dict, List, TypedDict

from ..types.sync import SyncEvent


class SyncHistoryListParams(TypedDict, total=False):
    body: Dict[str, int]


class SyncReplayParams(TypedDict, total=False):
    directory: str
    events: List[SyncEvent]


class SyncStealParams(TypedDict, total=False):
    sessionID: str
