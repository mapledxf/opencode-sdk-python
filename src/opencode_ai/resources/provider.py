from __future__ import annotations

from typing import Any, Dict, TypedDict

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

__all__ = [
    "ProviderResource",
    "AsyncProviderResource",
    "ProviderOauthResource",
    "AsyncProviderOauthResource",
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


class ProviderOauthResource(SyncAPIResource):
    def authorize(
        self,
        provider_id: str,
        *,
        method: int | NotGiven = NOT_GIVEN,
        inputs: Dict[str, str] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderOauthAuthorizeResponse":
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return self._post(
            f"/provider/{provider_id}/oauth/authorize",
            body=maybe_transform(
                {
                    "method": method,
                    "inputs": inputs,
                },
                ProviderOauthAuthorizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderOauthAuthorizeResponse,
        )

    def callback(
        self,
        provider_id: str,
        *,
        method: int | NotGiven = NOT_GIVEN,
        code: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderOauthCallbackResponse":
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return self._post(
            f"/provider/{provider_id}/oauth/callback",
            body=maybe_transform(
                {
                    "method": method,
                    "code": code,
                },
                ProviderOauthCallbackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderOauthCallbackResponse,
        )


class AsyncProviderOauthResource(AsyncAPIResource):
    async def authorize(
        self,
        provider_id: str,
        *,
        method: int | NotGiven = NOT_GIVEN,
        inputs: Dict[str, str] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderOauthAuthorizeResponse":
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return await self._post(
            f"/provider/{provider_id}/oauth/authorize",
            body=await async_maybe_transform(
                {
                    "method": method,
                    "inputs": inputs,
                },
                ProviderOauthAuthorizeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderOauthAuthorizeResponse,
        )

    async def callback(
        self,
        provider_id: str,
        *,
        method: int | NotGiven = NOT_GIVEN,
        code: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderOauthCallbackResponse":
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return await self._post(
            f"/provider/{provider_id}/oauth/callback",
            body=await async_maybe_transform(
                {
                    "method": method,
                    "code": code,
                },
                ProviderOauthCallbackParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderOauthCallbackResponse,
        )


class ProviderResource(SyncAPIResource):
    oauth: ProviderOauthResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.oauth = ProviderOauthResource(client)

    @cached_property
    def with_raw_response(self) -> ProviderResourceWithRawResponse:
        return ProviderResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ProviderResourceWithStreamingResponse:
        return ProviderResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderListResponse":
        return self._get(
            "/provider",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderListResponse,
        )

    def auth(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderAuthResponse":
        return self._get(
            "/provider/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderAuthResponse,
        )


class AsyncProviderResource(AsyncAPIResource):
    oauth: AsyncProviderOauthResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.oauth = AsyncProviderOauthResource(client)

    @cached_property
    def with_raw_response(self) -> AsyncProviderResourceWithRawResponse:
        return AsyncProviderResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncProviderResourceWithStreamingResponse:
        return AsyncProviderResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderListResponse":
        return await self._get(
            "/provider",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderListResponse,
        )

    async def auth(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "ProviderAuthResponse":
        return await self._get(
            "/provider/auth",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderAuthResponse,
        )


class ProviderResourceWithRawResponse:
    def __init__(self, provider: ProviderResource) -> None:
        self._provider = provider

        self.list = to_raw_response_wrapper(provider.list)
        self.auth = to_raw_response_wrapper(provider.auth)


class AsyncProviderResourceWithRawResponse:
    def __init__(self, provider: AsyncProviderResource) -> None:
        self._provider = provider

        self.list = async_to_raw_response_wrapper(provider.list)
        self.auth = async_to_raw_response_wrapper(provider.auth)


class ProviderResourceWithStreamingResponse:
    def __init__(self, provider: ProviderResource) -> None:
        self._provider = provider


class AsyncProviderResourceWithStreamingResponse:
    def __init__(self, provider: AsyncProviderResource) -> None:
        self._provider = provider


class ProviderOauthAuthorizeParams(TypedDict, total=False):
    method: int
    inputs: Dict[str, str]


class ProviderOauthCallbackParams(TypedDict, total=False):
    method: int
    code: str


class ProviderListResponse(BaseModel):
    all: list | None = None
    default: list | None = None
    connected: list | None = None


class ProviderAuthResponse(BaseModel):
    methods: list | None = None


class ProviderOauthAuthorizeResponse(BaseModel):
    url: str | None = None


class ProviderOauthCallbackResponse(BaseModel):
    success: bool | None = None
