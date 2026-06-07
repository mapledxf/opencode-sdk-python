from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict

import httpx

from ._base import _build_query
from ..._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.session_diff_response import SessionDiffResponse
from ...types.session_message_response import SessionMessageResponse
from ...types.session_messages_response import SessionMessagesResponse

if TYPE_CHECKING:
    from ._core import SessionResource, AsyncSessionResource

__all__ = [
    "SessionMessagesResource",
    "AsyncSessionMessagesResource",
]


class SessionMessagesResource(SyncAPIResource):
    def __init__(self, session: "SessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> SessionMessagesResourceWithRawResponse:
        return SessionMessagesResourceWithRawResponse(self)

    def list(
        self,
        session_id: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        before: str | NotGiven = NOT_GIVEN,
        filter: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._get(
            f"/session/{session_id}/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    limit=limit,
                    before=before,
                    filter=filter,
                    directory=directory,
                    workspace=workspace,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessagesResponse,
        )

    def get(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessageResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return self._session._get(
            f"/session/{session_id}/messages/{message_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessageResponse,
        )

    def delete(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessageResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return self._session._delete(
            f"/session/{session_id}/messages/{message_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessageResponse,
        )

    def diff(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionDiffResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return self._session._post(
            f"/session/{session_id}/messages/{message_id}/diff",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionDiffResponse,
        )


class AsyncSessionMessagesResource(AsyncAPIResource):
    def __init__(self, session: "AsyncSessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> AsyncSessionMessagesResourceWithRawResponse:
        return AsyncSessionMessagesResourceWithRawResponse(self)

    async def list(
        self,
        session_id: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        before: str | NotGiven = NOT_GIVEN,
        filter: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._get(
            f"/session/{session_id}/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    limit=limit,
                    before=before,
                    filter=filter,
                    directory=directory,
                    workspace=workspace,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessagesResponse,
        )

    async def get(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessageResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return await self._session._get(
            f"/session/{session_id}/messages/{message_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessageResponse,
        )

    async def delete(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionMessageResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return await self._session._delete(
            f"/session/{session_id}/messages/{message_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionMessageResponse,
        )

    async def diff(
        self,
        session_id: str,
        message_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionDiffResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return await self._session._post(
            f"/session/{session_id}/messages/{message_id}/diff",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionDiffResponse,
        )


class SessionMessagesResourceWithRawResponse:
    def __init__(self, messages: SessionMessagesResource) -> None:
        self._messages = messages

        self.list = to_raw_response_wrapper(messages.list)
        self.get = to_raw_response_wrapper(messages.get)
        self.delete = to_raw_response_wrapper(messages.delete)
        self.diff = to_raw_response_wrapper(messages.diff)


class AsyncSessionMessagesResourceWithRawResponse:
    def __init__(self, messages: AsyncSessionMessagesResource) -> None:
        self._messages = messages

        self.list = async_to_raw_response_wrapper(messages.list)
        self.get = async_to_raw_response_wrapper(messages.get)
        self.delete = async_to_raw_response_wrapper(messages.delete)
        self.diff = async_to_raw_response_wrapper(messages.diff)
