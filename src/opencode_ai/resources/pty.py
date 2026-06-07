from __future__ import annotations

from typing import Any, Dict, List

import httpx

from .._models import BaseModel
from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options

__all__ = ["PtyResource", "AsyncPtyResource"]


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


class PtyResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PtyResourceWithRawResponse:
        return PtyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PtyResourceWithStreamingResponse:
        return PtyResourceWithStreamingResponse(self)

    def shells(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyShellsResponse":
        return self._get(
            "/pty/shells",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyShellsResponse,
        )

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyListResponse":
        return self._get(
            "/pty",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyListResponse,
        )

    def create(
        self,
        *,
        command: str | NotGiven = NOT_GIVEN,
        args: List[str] | NotGiven = NOT_GIVEN,
        cwd: str | NotGiven = NOT_GIVEN,
        title: str | NotGiven = NOT_GIVEN,
        env: Dict[str, str] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyCreateResponse":
        return self._post(
            "/pty",
            body=maybe_transform(
                {
                    "command": command,
                    "args": args,
                    "cwd": cwd,
                    "title": title,
                    "env": env,
                },
                PtyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyCreateResponse,
        )

    def get(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyGetResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return self._get(
            f"/pty/{pty_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyGetResponse,
        )

    def update(
        self,
        pty_id: str,
        *,
        title: str | NotGiven = NOT_GIVEN,
        size: "PtySize | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyUpdateResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return self._put(
            f"/pty/{pty_id}",
            body=maybe_transform(
                {
                    "title": title,
                    "size": size,
                },
                PtyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyUpdateResponse,
        )

    def remove(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyRemoveResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return self._delete(
            f"/pty/{pty_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyRemoveResponse,
        )

    def connect_token(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyConnectTokenResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return self._post(
            f"/pty/{pty_id}/connect_token",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyConnectTokenResponse,
        )

    def connect(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        ticket: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return self._get(
            f"/pty/{pty_id}/connect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query, directory=directory, workspace=workspace, cursor=cursor, ticket=ticket
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class AsyncPtyResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPtyResourceWithRawResponse:
        return AsyncPtyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPtyResourceWithStreamingResponse:
        return AsyncPtyResourceWithStreamingResponse(self)

    async def shells(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyShellsResponse":
        return await self._get(
            "/pty/shells",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyShellsResponse,
        )

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyListResponse":
        return await self._get(
            "/pty",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyListResponse,
        )

    async def create(
        self,
        *,
        command: str | NotGiven = NOT_GIVEN,
        args: List[str] | NotGiven = NOT_GIVEN,
        cwd: str | NotGiven = NOT_GIVEN,
        title: str | NotGiven = NOT_GIVEN,
        env: Dict[str, str] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyCreateResponse":
        return await self._post(
            "/pty",
            body=await async_maybe_transform(
                {
                    "command": command,
                    "args": args,
                    "cwd": cwd,
                    "title": title,
                    "env": env,
                },
                PtyCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyCreateResponse,
        )

    async def get(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyGetResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return await self._get(
            f"/pty/{pty_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyGetResponse,
        )

    async def update(
        self,
        pty_id: str,
        *,
        title: str | NotGiven = NOT_GIVEN,
        size: "PtySize | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyUpdateResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return await self._put(
            f"/pty/{pty_id}",
            body=await async_maybe_transform(
                {
                    "title": title,
                    "size": size,
                },
                PtyUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyUpdateResponse,
        )

    async def remove(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyRemoveResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return await self._delete(
            f"/pty/{pty_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyRemoveResponse,
        )

    async def connect_token(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PtyConnectTokenResponse":
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return await self._post(
            f"/pty/{pty_id}/connect_token",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PtyConnectTokenResponse,
        )

    async def connect(
        self,
        pty_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        ticket: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        if not pty_id:
            raise ValueError(f"Expected a non-empty value for `pty_id` but received {pty_id!r}")
        return await self._get(
            f"/pty/{pty_id}/connect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query, directory=directory, workspace=workspace, cursor=cursor, ticket=ticket
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class PtyResourceWithRawResponse:
    def __init__(self, pty: PtyResource) -> None:
        self._pty = pty

        self.shells = to_raw_response_wrapper(pty.shells)
        self.list = to_raw_response_wrapper(pty.list)
        self.create = to_raw_response_wrapper(pty.create)
        self.get = to_raw_response_wrapper(pty.get)
        self.update = to_raw_response_wrapper(pty.update)
        self.remove = to_raw_response_wrapper(pty.remove)
        self.connect_token = to_raw_response_wrapper(pty.connect_token)
        self.connect = to_raw_response_wrapper(pty.connect)


class AsyncPtyResourceWithRawResponse:
    def __init__(self, pty: AsyncPtyResource) -> None:
        self._pty = pty

        self.shells = async_to_raw_response_wrapper(pty.shells)
        self.list = async_to_raw_response_wrapper(pty.list)
        self.create = async_to_raw_response_wrapper(pty.create)
        self.get = async_to_raw_response_wrapper(pty.get)
        self.update = async_to_raw_response_wrapper(pty.update)
        self.remove = async_to_raw_response_wrapper(pty.remove)
        self.connect_token = async_to_raw_response_wrapper(pty.connect_token)
        self.connect = async_to_raw_response_wrapper(pty.connect)


class PtyResourceWithStreamingResponse:
    def __init__(self, pty: PtyResource) -> None:
        self._pty = pty


class AsyncPtyResourceWithStreamingResponse:
    def __init__(self, pty: AsyncPtyResource) -> None:
        self._pty = pty


from typing import Dict, List, TypedDict


class PtySize(TypedDict):
    rows: int
    cols: int


class PtyCreateParams(TypedDict, total=False):
    command: str
    args: List[str]
    cwd: str
    title: str
    env: Dict[str, str]


class PtyUpdateParams(TypedDict, total=False):
    title: str
    size: PtySize


class PtyShellsResponse(BaseModel):
    shells: list["ShellInfo"] | None = None


class ShellInfo(BaseModel):
    id: str | None = None
    name: str | None = None
    path: str | None = None
    args: list[str] | None = None


class PtyListResponse(BaseModel):
    sessions: list["PtySession"] | None = None


class PtySession(BaseModel):
    id: str | None = None
    title: str | None = None
    command: str | None = None
    cwd: str | None = None
    status: str | None = None


class PtyCreateResponse(BaseModel):
    id: str | None = None
    title: str | None = None
    command: str | None = None
    cwd: str | None = None
    status: str | None = None


class PtyGetResponse(BaseModel):
    id: str | None = None
    title: str | None = None
    command: str | None = None
    cwd: str | None = None
    status: str | None = None


class PtyUpdateResponse(BaseModel):
    id: str | None = None
    title: str | None = None


class PtyRemoveResponse(BaseModel):
    success: bool | None = None


class PtyConnectTokenResponse(BaseModel):
    token: str | None = None
    url: str | None = None
