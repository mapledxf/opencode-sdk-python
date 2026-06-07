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
from ...types.session_update_params import SessionUpdateParams
from ...types.session_delete_response import SessionDeleteResponse

if TYPE_CHECKING:
    from ._core import SessionResource, AsyncSessionResource

__all__ = [
    "SessionItemResource",
    "AsyncSessionItemResource",
]


class SessionItemResource(SyncAPIResource):
    def __init__(self, session: "SessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> SessionItemResourceWithRawResponse:
        return SessionItemResourceWithRawResponse(self)

    def get(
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
        return self._session._get(
            f"/session/{session_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def update(
        self,
        session_id: str,
        *,
        title: str | NotGiven = NOT_GIVEN,
        permission: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        time: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._patch(
            f"/session/{session_id}",
            body=maybe_transform(
                {
                    "title": title,
                    "permission": permission,
                    "time": time,
                },
                SessionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def delete(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionDeleteResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._delete(
            f"/session/{session_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionDeleteResponse,
        )

    def share(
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
            f"/session/{session_id}/share",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    def unshare(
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
        return self._session._delete(
            f"/session/{session_id}/share",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )


class AsyncSessionItemResource(AsyncAPIResource):
    def __init__(self, session: "AsyncSessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> AsyncSessionItemResourceWithRawResponse:
        return AsyncSessionItemResourceWithRawResponse(self)

    async def get(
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
        return await self._session._get(
            f"/session/{session_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def update(
        self,
        session_id: str,
        *,
        title: str | NotGiven = NOT_GIVEN,
        permission: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        time: "Dict[str, Any] | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Session:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._patch(
            f"/session/{session_id}",
            body=await async_maybe_transform(
                {
                    "title": title,
                    "permission": permission,
                    "time": time,
                },
                SessionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def delete(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionDeleteResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._delete(
            f"/session/{session_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionDeleteResponse,
        )

    async def share(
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
            f"/session/{session_id}/share",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )

    async def unshare(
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
        return await self._session._delete(
            f"/session/{session_id}/share",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=Session,
        )


class SessionItemResourceWithRawResponse:
    def __init__(self, item: SessionItemResource) -> None:
        self._item = item

        self.get = to_raw_response_wrapper(item.get)
        self.update = to_raw_response_wrapper(item.update)
        self.delete = to_raw_response_wrapper(item.delete)
        self.share = to_raw_response_wrapper(item.share)
        self.unshare = to_raw_response_wrapper(item.unshare)


class AsyncSessionItemResourceWithRawResponse:
    def __init__(self, item: AsyncSessionItemResource) -> None:
        self._item = item

        self.get = async_to_raw_response_wrapper(item.get)
        self.update = async_to_raw_response_wrapper(item.update)
        self.delete = async_to_raw_response_wrapper(item.delete)
        self.share = async_to_raw_response_wrapper(item.share)
        self.unshare = async_to_raw_response_wrapper(item.unshare)
