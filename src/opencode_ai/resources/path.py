from __future__ import annotations

from typing import Any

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

__all__ = [
    "PathResource",
    "AsyncPathResource",
    "PathResourceWithRawResponse",
    "AsyncPathResourceWithRawResponse",
    "PathResourceWithStreamingResponse",
    "AsyncPathResourceWithStreamingResponse",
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


class PathResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PathResourceWithRawResponse:
        return PathResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PathResourceWithStreamingResponse:
        return PathResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PathGetResponse":
        return self._get(
            "/path",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PathGetResponse,
        )


class AsyncPathResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPathResourceWithRawResponse:
        return AsyncPathResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPathResourceWithStreamingResponse:
        return AsyncPathResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "PathGetResponse":
        return await self._get(
            "/path",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=PathGetResponse,
        )


class PathResourceWithRawResponse:
    def __init__(self, path: PathResource) -> None:
        self._path = path

        self.get = to_raw_response_wrapper(path.get)


class AsyncPathResourceWithRawResponse:
    def __init__(self, path: AsyncPathResource) -> None:
        self._path = path

        self.get = async_to_raw_response_wrapper(path.get)


class PathResourceWithStreamingResponse:
    def __init__(self, path: PathResource) -> None:
        self._path = path


class AsyncPathResourceWithStreamingResponse:
    def __init__(self, path: AsyncPathResource) -> None:
        self._path = path


from .._models import BaseModel


class PathGetResponse(BaseModel):
    path: str | None = None
