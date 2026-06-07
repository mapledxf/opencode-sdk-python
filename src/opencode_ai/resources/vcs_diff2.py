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

__all__ = ["VcsDiff2Resource", "AsyncVcsDiff2Resource"]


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


class VcsDiff2Resource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> VcsDiff2ResourceWithRawResponse:
        return VcsDiff2ResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VcsDiff2ResourceWithStreamingResponse:
        return VcsDiff2ResourceWithStreamingResponse(self)

    def raw(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsDiff2RawResponse":
        return self._get(
            "/vcs/diff/raw",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsDiff2RawResponse,
        )


class AsyncVcsDiff2Resource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncVcsDiff2ResourceWithRawResponse:
        return AsyncVcsDiff2ResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVcsDiff2ResourceWithStreamingResponse:
        return AsyncVcsDiff2ResourceWithStreamingResponse(self)

    async def raw(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsDiff2RawResponse":
        return await self._get(
            "/vcs/diff/raw",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsDiff2RawResponse,
        )


class VcsDiff2ResourceWithRawResponse:
    def __init__(self, vcs_diff2: VcsDiff2Resource) -> None:
        self._vcs_diff2 = vcs_diff2
        self.raw = to_raw_response_wrapper(vcs_diff2.raw)


class AsyncVcsDiff2ResourceWithRawResponse:
    def __init__(self, vcs_diff2: AsyncVcsDiff2Resource) -> None:
        self._vcs_diff2 = vcs_diff2
        self.raw = async_to_raw_response_wrapper(vcs_diff2.raw)


class VcsDiff2ResourceWithStreamingResponse:
    def __init__(self, vcs_diff2: VcsDiff2Resource) -> None:
        self._vcs_diff2 = vcs_diff2


class AsyncVcsDiff2ResourceWithStreamingResponse:
    def __init__(self, vcs_diff2: AsyncVcsDiff2Resource) -> None:
        self._vcs_diff2 = vcs_diff2


from ..types.vcs import VcsDiffRawResponse


VcsDiff2RawResponse = VcsDiffRawResponse
