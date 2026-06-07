from __future__ import annotations

from typing import List, TypedDict

import httpx

from .._models import BaseModel
from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options

__all__ = ["ToolResource", "AsyncToolResource"]


def _build_query(
    extra_query: Query | None,
    **kwargs: str | NotGiven,
) -> Query | None:
    query = {k: v for k, v in kwargs.items() if is_given(v)}
    if extra_query:
        return {**extra_query, **query}
    if query:
        return query
    return None


class ToolResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ToolResourceWithRawResponse:
        return ToolResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ToolResourceWithStreamingResponse:
        return ToolResourceWithStreamingResponse(self)

    def list(
        self,
        provider: str,
        model: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ToolListResponse":
        return self._get(
            "/experimental/tool",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    provider=provider,
                    model=model,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ToolListResponse,
        )

    def ids(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ToolIdsResponse":
        return self._get(
            "/experimental/tool/ids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ToolIdsResponse,
        )


class AsyncToolResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncToolResourceWithRawResponse:
        return AsyncToolResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncToolResourceWithStreamingResponse:
        return AsyncToolResourceWithStreamingResponse(self)

    async def list(
        self,
        provider: str,
        model: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ToolListResponse":
        return await self._get(
            "/experimental/tool",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    provider=provider,
                    model=model,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ToolListResponse,
        )

    async def ids(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ToolIdsResponse":
        return await self._get(
            "/experimental/tool/ids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ToolIdsResponse,
        )


class ToolResourceWithRawResponse:
    def __init__(self, tool: ToolResource) -> None:
        self._tool = tool

        self.list = to_raw_response_wrapper(tool.list)
        self.ids = to_raw_response_wrapper(tool.ids)


class AsyncToolResourceWithRawResponse:
    def __init__(self, tool: AsyncToolResource) -> None:
        self._tool = tool

        self.list = async_to_raw_response_wrapper(tool.list)
        self.ids = async_to_raw_response_wrapper(tool.ids)


class ToolResourceWithStreamingResponse:
    def __init__(self, tool: ToolResource) -> None:
        self._tool = tool


class AsyncToolResourceWithStreamingResponse:
    def __init__(self, tool: AsyncToolResource) -> None:
        self._tool = tool


class ToolListResponse(BaseModel):
    tools: list["ToolInfo"] | None = None


class ToolInfo(BaseModel):
    id: str | None = None
    name: str | None = None
    description: str | None = None


class ToolIdsResponse(BaseModel):
    ids: list[str] | None = None
