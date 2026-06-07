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

__all__ = [
    "FormatterResource",
    "AsyncFormatterResource",
    "FormatterResourceWithRawResponse",
    "AsyncFormatterResourceWithRawResponse",
    "FormatterResourceWithStreamingResponse",
    "AsyncFormatterResourceWithStreamingResponse",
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


class FormatterResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> FormatterResourceWithRawResponse:
        return FormatterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FormatterResourceWithStreamingResponse:
        return FormatterResourceWithStreamingResponse(self)

    def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "FormatterStatusResponse":
        return self._get(
            "/formatter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=FormatterStatusResponse,
        )


class AsyncFormatterResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncFormatterResourceWithRawResponse:
        return AsyncFormatterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFormatterResourceWithStreamingResponse:
        return AsyncFormatterResourceWithStreamingResponse(self)

    async def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "FormatterStatusResponse":
        return await self._get(
            "/formatter",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=FormatterStatusResponse,
        )


class FormatterResourceWithRawResponse:
    def __init__(self, formatter: FormatterResource) -> None:
        self._formatter = formatter

        self.status = to_raw_response_wrapper(formatter.status)


class AsyncFormatterResourceWithRawResponse:
    def __init__(self, formatter: AsyncFormatterResource) -> None:
        self._formatter = formatter

        self.status = async_to_raw_response_wrapper(formatter.status)


class FormatterResourceWithStreamingResponse:
    def __init__(self, formatter: FormatterResource) -> None:
        self._formatter = formatter


class AsyncFormatterResourceWithStreamingResponse:
    def __init__(self, formatter: AsyncFormatterResource) -> None:
        self._formatter = formatter


from .._models import BaseModel


class FormatterStatusResponse(BaseModel):
    status: str | None = None
