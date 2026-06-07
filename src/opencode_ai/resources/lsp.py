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
    "LspResource",
    "AsyncLspResource",
    "LspResourceWithRawResponse",
    "AsyncLspResourceWithRawResponse",
    "LspResourceWithStreamingResponse",
    "AsyncLspResourceWithStreamingResponse",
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


class LspResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> LspResourceWithRawResponse:
        return LspResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LspResourceWithStreamingResponse:
        return LspResourceWithStreamingResponse(self)

    def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "LspStatusResponse":
        return self._get(
            "/lsp",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=LspStatusResponse,
        )


class AsyncLspResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncLspResourceWithRawResponse:
        return AsyncLspResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLspResourceWithStreamingResponse:
        return AsyncLspResourceWithStreamingResponse(self)

    async def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "LspStatusResponse":
        return await self._get(
            "/lsp",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=LspStatusResponse,
        )


class LspResourceWithRawResponse:
    def __init__(self, lsp: LspResource) -> None:
        self._lsp = lsp

        self.status = to_raw_response_wrapper(lsp.status)


class AsyncLspResourceWithRawResponse:
    def __init__(self, lsp: AsyncLspResource) -> None:
        self._lsp = lsp

        self.status = async_to_raw_response_wrapper(lsp.status)


class LspResourceWithStreamingResponse:
    def __init__(self, lsp: LspResource) -> None:
        self._lsp = lsp


class AsyncLspResourceWithStreamingResponse:
    def __init__(self, lsp: AsyncLspResource) -> None:
        self._lsp = lsp


from .._models import BaseModel


class LspStatusResponse(BaseModel):
    status: str | None = None
