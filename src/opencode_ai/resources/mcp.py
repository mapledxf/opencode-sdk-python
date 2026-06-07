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

__all__ = ["McpResource", "AsyncMcpResource", "McpAuthResource", "AsyncMcpAuthResource"]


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


class McpAuthResource(SyncAPIResource):
    def remove(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthRemoveResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._delete(
            f"/mcp/{name}/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthRemoveResponse,
        )

    def start(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthStartResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            f"/mcp/{name}/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthStartResponse,
        )

    def callback(
        self,
        name: str,
        *,
        code: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthCallbackResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            f"/mcp/{name}/auth/callback",
            body=maybe_transform(
                {
                    "code": code,
                },
                McpAuthCallbackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthCallbackResponse,
        )

    def authenticate(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthAuthenticateResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            f"/mcp/{name}/auth/authenticate",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthAuthenticateResponse,
        )


class AsyncMcpAuthResource(AsyncAPIResource):
    async def remove(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthRemoveResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._delete(
            f"/mcp/{name}/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthRemoveResponse,
        )

    async def start(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthStartResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            f"/mcp/{name}/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthStartResponse,
        )

    async def callback(
        self,
        name: str,
        *,
        code: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthCallbackResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            f"/mcp/{name}/auth/callback",
            body=await async_maybe_transform(
                {
                    "code": code,
                },
                McpAuthCallbackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthCallbackResponse,
        )

    async def authenticate(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAuthAuthenticateResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            f"/mcp/{name}/auth/authenticate",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAuthAuthenticateResponse,
        )


class McpResource(SyncAPIResource):
    auth: McpAuthResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.auth = McpAuthResource(client)

    @cached_property
    def with_raw_response(self) -> McpResourceWithRawResponse:
        return McpResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> McpResourceWithStreamingResponse:
        return McpResourceWithStreamingResponse(self)

    def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpStatusResponse":
        return self._get(
            "/mcp",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpStatusResponse,
        )

    def add(
        self,
        *,
        name: str | NotGiven = NOT_GIVEN,
        config: "McpConfig | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAddResponse":
        return self._post(
            "/mcp",
            body=maybe_transform(
                {
                    "name": name,
                    "config": config,
                },
                McpAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAddResponse,
        )

    def connect(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpConnectResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            f"/mcp/{name}/connect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpConnectResponse,
        )

    def disconnect(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpDisconnectResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return self._post(
            f"/mcp/{name}/disconnect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpDisconnectResponse,
        )


class AsyncMcpResource(AsyncAPIResource):
    auth: AsyncMcpAuthResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.auth = AsyncMcpAuthResource(client)

    @cached_property
    def with_raw_response(self) -> AsyncMcpResourceWithRawResponse:
        return AsyncMcpResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMcpResourceWithStreamingResponse:
        return AsyncMcpResourceWithStreamingResponse(self)

    async def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpStatusResponse":
        return await self._get(
            "/mcp",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpStatusResponse,
        )

    async def add(
        self,
        *,
        name: str | NotGiven = NOT_GIVEN,
        config: "McpConfig | NotGiven" = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpAddResponse":
        return await self._post(
            "/mcp",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "config": config,
                },
                McpAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpAddResponse,
        )

    async def connect(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpConnectResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            f"/mcp/{name}/connect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpConnectResponse,
        )

    async def disconnect(
        self,
        name: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "McpDisconnectResponse":
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        return await self._post(
            f"/mcp/{name}/disconnect",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=McpDisconnectResponse,
        )


class McpResourceWithRawResponse:
    def __init__(self, mcp: McpResource) -> None:
        self._mcp = mcp

        self.status = to_raw_response_wrapper(mcp.status)
        self.add = to_raw_response_wrapper(mcp.add)
        self.connect = to_raw_response_wrapper(mcp.connect)
        self.disconnect = to_raw_response_wrapper(mcp.disconnect)


class AsyncMcpResourceWithRawResponse:
    def __init__(self, mcp: AsyncMcpResource) -> None:
        self._mcp = mcp

        self.status = async_to_raw_response_wrapper(mcp.status)
        self.add = async_to_raw_response_wrapper(mcp.add)
        self.connect = async_to_raw_response_wrapper(mcp.connect)
        self.disconnect = async_to_raw_response_wrapper(mcp.disconnect)


class McpResourceWithStreamingResponse:
    def __init__(self, mcp: McpResource) -> None:
        self._mcp = mcp


class AsyncMcpResourceWithStreamingResponse:
    def __init__(self, mcp: AsyncMcpResource) -> None:
        self._mcp = mcp


from typing import Dict, List, Union, TypedDict


class McpLocalConfig(TypedDict, total=False):
    type: str
    command: str
    args: List[str]
    env: Dict[str, str]


class McpRemoteConfig(TypedDict, total=False):
    type: str
    url: str
    headers: Dict[str, str]


McpConfig = Union[McpLocalConfig, McpRemoteConfig]


class McpAddParams(TypedDict, total=False):
    name: str
    config: McpConfig


class McpAuthCallbackParams(TypedDict, total=False):
    code: str


class McpStatusResponse(BaseModel):
    gitnexus: dict | None = None


class McpServer(BaseModel):
    name: str | None = None
    status: str | None = None
    tools: list[str] | None = None


class McpAddResponse(BaseModel):
    name: str | None = None
    status: str | None = None


class McpConnectResponse(BaseModel):
    success: bool | None = None


class McpDisconnectResponse(BaseModel):
    success: bool | None = None


class McpAuthRemoveResponse(BaseModel):
    success: bool | None = None


class McpAuthStartResponse(BaseModel):
    url: str | None = None
    state: str | None = None


class McpAuthCallbackResponse(BaseModel):
    success: bool | None = None


class McpAuthAuthenticateResponse(BaseModel):
    success: bool | None = None
