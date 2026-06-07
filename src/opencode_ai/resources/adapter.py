from __future__ import annotations

from typing import Any

import httpx

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options

__all__ = ["AdapterResource", "AsyncAdapterResource"]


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


class AdapterResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AdapterResourceWithRawResponse:
        return AdapterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AdapterResourceWithStreamingResponse:
        return AdapterResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AdapterListResponse:
        return self._get(
            "/experimental/workspace/adapter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=AdapterListResponse,
        )


class AsyncAdapterResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAdapterResourceWithRawResponse:
        return AsyncAdapterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAdapterResourceWithStreamingResponse:
        return AsyncAdapterResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AdapterListResponse:
        return await self._get(
            "/experimental/workspace/adapter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=AdapterListResponse,
        )


class AdapterResourceWithRawResponse:
    def __init__(self, adapter: AdapterResource) -> None:
        self._adapter = adapter

        self.list = to_raw_response_wrapper(adapter.list)


class AsyncAdapterResourceWithRawResponse:
    def __init__(self, adapter: AsyncAdapterResource) -> None:
        self._adapter = adapter

        self.list = async_to_raw_response_wrapper(adapter.list)


class AdapterResourceWithStreamingResponse:
    def __init__(self, adapter: AdapterResource) -> None:
        self._adapter = adapter


class AsyncAdapterResourceWithStreamingResponse:
    def __init__(self, adapter: AsyncAdapterResource) -> None:
        self._adapter = adapter


from .._models import BaseModel


class AdapterItem(BaseModel):
    type: str | None = None
    name: str | None = None
    description: str | None = None


class AdapterListResponse(BaseModel):
    adapters: list[AdapterItem] | None = None
