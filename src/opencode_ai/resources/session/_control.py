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
from ...types.session_init_response import SessionInitResponse
from ...types.session_abort_response import SessionAbortResponse

if TYPE_CHECKING:
    from ._core import SessionResource, AsyncSessionResource


__all__ = [
    "SessionControlResource",
    "AsyncSessionControlResource",
]


class SessionControlResource(SyncAPIResource):
    def __init__(self, session: "SessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> SessionControlResourceWithRawResponse:
        return SessionControlResourceWithRawResponse(self)

    def init(
        self,
        session_id: str,
        *,
        model_id: str | NotGiven = NOT_GIVEN,
        provider_id: str | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionInitResponse:
        from ...types import session_init_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/init",
            body=maybe_transform(
                {
                    "model_id": model_id,
                    "provider_id": provider_id,
                    "message_id": message_id,
                },
                session_init_params.SessionInitParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionInitResponse,
        )

    def abort(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionAbortResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/abort",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionAbortResponse,
        )

    def revert(
        self,
        session_id: str,
        *,
        message_id: str,
        part_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types import session_revert_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/revert",
            body=maybe_transform(
                {
                    "message_id": message_id,
                    "part_id": part_id,
                },
                session_revert_params.SessionRevertParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def unrevert(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/unrevert",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )


class AsyncSessionControlResource(AsyncAPIResource):
    def __init__(self, session: "AsyncSessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> AsyncSessionControlResourceWithRawResponse:
        return AsyncSessionControlResourceWithRawResponse(self)

    async def init(
        self,
        session_id: str,
        *,
        model_id: str | NotGiven = NOT_GIVEN,
        provider_id: str | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionInitResponse:
        from ...types import session_init_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/init",
            body=await async_maybe_transform(
                {
                    "model_id": model_id,
                    "provider_id": provider_id,
                    "message_id": message_id,
                },
                session_init_params.SessionInitParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionInitResponse,
        )

    async def abort(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionAbortResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/abort",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionAbortResponse,
        )

    async def revert(
        self,
        session_id: str,
        *,
        message_id: str,
        part_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        from ...types import session_revert_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/revert",
            body=await async_maybe_transform(
                {
                    "message_id": message_id,
                    "part_id": part_id,
                },
                session_revert_params.SessionRevertParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def unrevert(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/unrevert",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )


class SessionControlResourceWithRawResponse:
    def __init__(self, control: SessionControlResource) -> None:
        self._control = control

        self.init = to_raw_response_wrapper(control.init)
        self.abort = to_raw_response_wrapper(control.abort)
        self.revert = to_raw_response_wrapper(control.revert)
        self.unrevert = to_raw_response_wrapper(control.unrevert)


class AsyncSessionControlResourceWithRawResponse:
    def __init__(self, control: AsyncSessionControlResource) -> None:
        self._control = control

        self.init = async_to_raw_response_wrapper(control.init)
        self.abort = async_to_raw_response_wrapper(control.abort)
        self.revert = async_to_raw_response_wrapper(control.revert)
        self.unrevert = async_to_raw_response_wrapper(control.unrevert)
