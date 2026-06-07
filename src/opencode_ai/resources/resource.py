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

__all__ = ["ResourceResource", "AsyncResourceResource"]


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


class ResourceResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ResourceResourceWithRawResponse:
        return ResourceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ResourceResourceWithStreamingResponse:
        return ResourceResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> ResourceListResponse:
        return self._get(
            "/experimental/resource",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ResourceListResponse,
        )


class AsyncResourceResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncResourceResourceWithRawResponse:
        return AsyncResourceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncResourceResourceWithStreamingResponse:
        return AsyncResourceResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> ResourceListResponse:
        return await self._get(
            "/experimental/resource",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ResourceListResponse,
        )


class ResourceResourceWithRawResponse:
    def __init__(self, resource: ResourceResource) -> None:
        self._resource = resource

        self.list = to_raw_response_wrapper(resource.list)


class AsyncResourceResourceWithRawResponse:
    def __init__(self, resource: AsyncResourceResource) -> None:
        self._resource = resource

        self.list = async_to_raw_response_wrapper(resource.list)


class ResourceResourceWithStreamingResponse:
    def __init__(self, resource: ResourceResource) -> None:
        self._resource = resource


class AsyncResourceResourceWithStreamingResponse:
    def __init__(self, resource: AsyncResourceResource) -> None:
        self._resource = resource


from .._models import BaseModel


class McpResourceItem(BaseModel):
    name: str | None = None
    uri: str | None = None
    description: str | None = None
    mime_type: str | None = None
    client: str | None = None


class ResourceListResponse(BaseModel):
    resources: dict[str, McpResourceItem] | None = None
