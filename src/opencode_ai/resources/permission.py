from __future__ import annotations

from typing import Any, Literal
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
from ..types.permission import (
    PermissionRequestResponse,
)

__all__ = [
    "PermissionResource",
    "AsyncPermissionResource",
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


class PermissionResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PermissionResourceWithRawResponse:
        return PermissionResourceWithRawResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> PermissionRequestResponse:
        return self._get(
            "/permission",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PermissionRequestResponse,
        )

    def reply(
        self,
        request_id: str,
        *,
        reply: Literal["once", "always", "reject"] | NotGiven = NOT_GIVEN,
        message: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not request_id:
            raise ValueError(f"Expected a non-empty value for `request_id` but received {request_id!r}")
        return self._post(
            f"/permission/{request_id}/reply",
            body=maybe_transform(
                {
                    "reply": reply,
                    "message": message,
                },
                PermissionReplyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def respond(
        self,
        session_id: str,
        permission_id: str,
        *,
        response: Literal["once", "always", "reject"] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not permission_id:
            raise ValueError(f"Expected a non-empty value for `permission_id` but received {permission_id!r}")
        return self._post(
            f"/session/{session_id}/permissions/{permission_id}",
            body=maybe_transform({"response": response}, PermissionRespondParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class AsyncPermissionResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPermissionResourceWithRawResponse:
        return AsyncPermissionResourceWithRawResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> PermissionRequestResponse:
        return await self._get(
            "/permission",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PermissionRequestResponse,
        )

    async def reply(
        self,
        request_id: str,
        *,
        reply: Literal["once", "always", "reject"] | NotGiven = NOT_GIVEN,
        message: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not request_id:
            raise ValueError(f"Expected a non-empty value for `request_id` but received {request_id!r}")
        return await self._post(
            f"/permission/{request_id}/reply",
            body=await async_maybe_transform(
                {
                    "reply": reply,
                    "message": message,
                },
                PermissionReplyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def respond(
        self,
        session_id: str,
        permission_id: str,
        *,
        response: Literal["once", "always", "reject"] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        if not permission_id:
            raise ValueError(f"Expected a non-empty value for `permission_id` but received {permission_id!r}")
        return await self._post(
            f"/session/{session_id}/permissions/{permission_id}",
            body=await async_maybe_transform({"response": response}, PermissionRespondParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class PermissionResourceWithRawResponse:
    def __init__(self, permission: PermissionResource) -> None:
        self._permission = permission

        self.list = to_raw_response_wrapper(permission.list)
        self.reply = to_raw_response_wrapper(permission.reply)
        self.respond = to_raw_response_wrapper(permission.respond)


class AsyncPermissionResourceWithRawResponse:
    def __init__(self, permission: AsyncPermissionResource) -> None:
        self._permission = permission

        self.list = async_to_raw_response_wrapper(permission.list)
        self.reply = async_to_raw_response_wrapper(permission.reply)
        self.respond = async_to_raw_response_wrapper(permission.respond)


from typing import Any, Literal, TypedDict


class PermissionReplyParams(TypedDict, total=False):
    reply: Literal["once", "always", "reject"]
    message: str


class PermissionRespondParams(TypedDict, total=False):
    response: Literal["once", "always", "reject"]
