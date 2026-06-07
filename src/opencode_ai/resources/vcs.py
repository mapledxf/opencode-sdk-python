from __future__ import annotations

from typing import Any, Literal

import httpx

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options

__all__ = ["VcsResource", "AsyncVcsResource"]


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


class VcsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> VcsResourceWithRawResponse:
        return VcsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VcsResourceWithStreamingResponse:
        return VcsResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsGetResponse":
        return self._get(
            "/vcs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsGetResponse,
        )

    def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsStatusResponse":
        return self._get(
            "/vcs/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsStatusResponse,
        )

    def diff(
        self,
        mode: Literal["git", "branch"],
        *,
        context: int | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsDiffResponse":
        return self._get(
            "/vcs/diff",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    mode=mode,
                    context=context,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsDiffResponse,
        )

    def apply(
        self,
        patch: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsApplyResponse":
        return self._post(
            "/vcs/apply",
            body=maybe_transform(
                {
                    "patch": patch,
                },
                VcsApplyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsApplyResponse,
        )


class AsyncVcsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncVcsResourceWithRawResponse:
        return AsyncVcsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVcsResourceWithStreamingResponse:
        return AsyncVcsResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsGetResponse":
        return await self._get(
            "/vcs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsGetResponse,
        )

    async def status(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsStatusResponse":
        return await self._get(
            "/vcs/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsStatusResponse,
        )

    async def diff(
        self,
        mode: Literal["git", "branch"],
        *,
        context: int | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsDiffResponse":
        return await self._get(
            "/vcs/diff",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    mode=mode,
                    context=context,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsDiffResponse,
        )

    async def apply(
        self,
        patch: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "VcsApplyResponse":
        return await self._post(
            "/vcs/apply",
            body=await async_maybe_transform(
                {
                    "patch": patch,
                },
                VcsApplyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=VcsApplyResponse,
        )


class VcsResourceWithRawResponse:
    def __init__(self, vcs: VcsResource) -> None:
        self._vcs = vcs

        self.get = to_raw_response_wrapper(vcs.get)
        self.status = to_raw_response_wrapper(vcs.status)
        self.diff = to_raw_response_wrapper(vcs.diff)
        self.apply = to_raw_response_wrapper(vcs.apply)


class AsyncVcsResourceWithRawResponse:
    def __init__(self, vcs: AsyncVcsResource) -> None:
        self._vcs = vcs

        self.get = async_to_raw_response_wrapper(vcs.get)
        self.status = async_to_raw_response_wrapper(vcs.status)
        self.diff = async_to_raw_response_wrapper(vcs.diff)
        self.apply = async_to_raw_response_wrapper(vcs.apply)


class VcsResourceWithStreamingResponse:
    def __init__(self, vcs: VcsResource) -> None:
        self._vcs = vcs


class AsyncVcsResourceWithStreamingResponse:
    def __init__(self, vcs: AsyncVcsResource) -> None:
        self._vcs = vcs


from typing import TypedDict

from ..types.vcs import (
    VcsInfo,
    VcsStatusResponse,
    VcsFileStatus,
    VcsDiffResponse,
    VcsFileDiff,
    VcsApplyResponse,
    VcsDiffRawResponse,
)


class VcsApplyParams(TypedDict, total=False):
    patch: str


VcsGetResponse = VcsInfo
