from __future__ import annotations

from typing import Any
from typing_extensions import TypeAlias

import httpx

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._streaming import Stream, AsyncStream
from .._base_client import make_request_options

__all__ = ["GlobalResource", "AsyncGlobalResource", "GlobalConfigResource", "AsyncGlobalConfigResource"]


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


class GlobalConfigResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> GlobalConfigResourceWithRawResponse:
        return GlobalConfigResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GlobalConfigResourceWithStreamingResponse:
        return GlobalConfigResourceWithStreamingResponse(self)

    def get(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalConfigResponse":
        return self._get(
            "/global/config",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalConfigResponse,
        )

    def update(
        self,
        *,
        config: Any | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalConfigResponse":
        return self._patch(
            "/global/config",
            body=maybe_transform({"config": config}, GlobalConfigUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalConfigResponse,
        )


class AsyncGlobalConfigResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncGlobalConfigResourceWithRawResponse:
        return AsyncGlobalConfigResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGlobalConfigResourceWithStreamingResponse:
        return AsyncGlobalConfigResourceWithStreamingResponse(self)

    async def get(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalConfigResponse":
        return await self._get(
            "/global/config",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalConfigResponse,
        )

    async def update(
        self,
        *,
        config: Any | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalConfigResponse":
        return await self._patch(
            "/global/config",
            body=await async_maybe_transform({"config": config}, GlobalConfigUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalConfigResponse,
        )


class GlobalConfigResourceWithRawResponse:
    def __init__(self, config: GlobalConfigResource) -> None:
        self._config = config

        self.get = to_raw_response_wrapper(config.get)
        self.update = to_raw_response_wrapper(config.update)


class AsyncGlobalConfigResourceWithRawResponse:
    def __init__(self, config: AsyncGlobalConfigResource) -> None:
        self._config = config

        self.get = async_to_raw_response_wrapper(config.get)
        self.update = async_to_raw_response_wrapper(config.update)


class GlobalConfigResourceWithStreamingResponse:
    def __init__(self, config: GlobalConfigResource) -> None:
        self._config = config


class AsyncGlobalConfigResourceWithStreamingResponse:
    def __init__(self, config: AsyncGlobalConfigResource) -> None:
        self._config = config


class GlobalResource(SyncAPIResource):
    config: GlobalConfigResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.config = GlobalConfigResource(client)

    @cached_property
    def with_raw_response(self) -> GlobalResourceWithRawResponse:
        return GlobalResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GlobalResourceWithStreamingResponse:
        return GlobalResourceWithStreamingResponse(self)

    def health(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalHealthResponse":
        return self._get(
            "/global/health",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalHealthResponse,
        )

    def event(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> Stream["GlobalEventResponse"]:
        return self._get(
            "/global/event",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=cast(Any, GlobalEventResponse),
            stream=True,
            stream_cls=Stream[GlobalEventResponse],
        )

    def dispose(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalDisposeResponse":
        return self._post(
            "/global/dispose",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalDisposeResponse,
        )

    def upgrade(
        self,
        *,
        target: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalUpgradeResponse":
        return self._post(
            "/global/upgrade",
            body=maybe_transform(
                {
                    "target": target,
                },
                GlobalUpgradeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalUpgradeResponse,
        )


class AsyncGlobalResource(AsyncAPIResource):
    config: AsyncGlobalConfigResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.config = AsyncGlobalConfigResource(client)

    @cached_property
    def with_raw_response(self) -> AsyncGlobalResourceWithRawResponse:
        return AsyncGlobalResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGlobalResourceWithStreamingResponse:
        return AsyncGlobalResourceWithStreamingResponse(self)

    async def health(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalHealthResponse":
        return await self._get(
            "/global/health",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalHealthResponse,
        )

    async def event(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AsyncStream["GlobalEventResponse"]:
        return await self._get(
            "/global/event",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=cast(Any, GlobalEventResponse),
            stream=True,
            stream_cls=AsyncStream[GlobalEventResponse],
        )

    async def dispose(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalDisposeResponse":
        return await self._post(
            "/global/dispose",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalDisposeResponse,
        )

    async def upgrade(
        self,
        *,
        target: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "GlobalUpgradeResponse":
        return await self._post(
            "/global/upgrade",
            body=await async_maybe_transform(
                {
                    "target": target,
                },
                GlobalUpgradeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=GlobalUpgradeResponse,
        )


class GlobalResourceWithRawResponse:
    def __init__(self, global_: GlobalResource) -> None:
        self._global = global_

        self.config = GlobalConfigResourceWithRawResponse(global_.config)
        self.health = to_raw_response_wrapper(global_.health)
        self.event = to_raw_response_wrapper(global_.event)
        self.dispose = to_raw_response_wrapper(global_.dispose)
        self.upgrade = to_raw_response_wrapper(global_.upgrade)


class AsyncGlobalResourceWithRawResponse:
    def __init__(self, global_: AsyncGlobalResource) -> None:
        self._global = global_

        self.config = AsyncGlobalConfigResourceWithRawResponse(global_.config)
        self.health = async_to_raw_response_wrapper(global_.health)
        self.event = async_to_raw_response_wrapper(global_.event)
        self.dispose = async_to_raw_response_wrapper(global_.dispose)
        self.upgrade = async_to_raw_response_wrapper(global_.upgrade)


class GlobalResourceWithStreamingResponse:
    def __init__(self, global_: GlobalResource) -> None:
        self._global = global_

        self.event = to_streamed_response_wrapper(global_.event)


class AsyncGlobalResourceWithStreamingResponse:
    def __init__(self, global_: AsyncGlobalResource) -> None:
        self._global = global_

        self.event = async_to_streamed_response_wrapper(global_.event)


from typing import Any, TypedDict

from .._models import BaseModel


class GlobalUpgradeParams(TypedDict, total=False):
    target: str


class GlobalConfigUpdateParams(TypedDict, total=False):
    config: Any


class GlobalHealthResponse(BaseModel):
    healthy: bool | None = None
    version: str | None = None


class GlobalEventResponse(BaseModel):
    pass


class GlobalDisposeResponse(BaseModel):
    success: bool | None = None


class GlobalUpgradeResponse(BaseModel):
    success: bool | None = None
    message: str | None = None


GlobalConfigResponse: TypeAlias = Any
