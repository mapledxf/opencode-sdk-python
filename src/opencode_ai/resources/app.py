
from __future__ import annotations

from typing import Dict, List
from typing_extensions import Literal

import httpx

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..types.agent import Agent as Agent
from ..types.skill import Skill as Skill
from .._base_client import make_request_options
from ..types.app_log_params import AppLogParams
from ..types.app_log_response import AppLogResponse
from ..types.app_providers_response import AppProvidersResponse

__all__ = ["AppResource", "AsyncAppResource"]


class AppResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AppResourceWithRawResponse:
        return AppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AppResourceWithStreamingResponse:
        return AppResourceWithStreamingResponse(self)

    def agents(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List[Agent]:
        """Get a list of all available AI agents in the OpenCode system."""
        return self._get(
            "/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "directory": directory,
                        "workspace": workspace,
                    },
                    AppAgentsParams,
                ),
            ),
            cast_to=List[Agent],
        )

    def log(
        self,
        *,
        level: Literal["debug", "info", "error", "warn"],
        message: str,
        service: str,
        extra: Dict[str, object] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AppLogResponse:
        """
        Write a log entry to the server logs

        Args:
          level: Log level

          message: Log message

          service: Service name for the log entry

          extra: Additional metadata for the log entry

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/log",
            body=maybe_transform(
                {
                    "level": level,
                    "message": message,
                    "service": service,
                    "extra": extra,
                },
                AppLogParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppLogResponse,
        )

    def providers(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AppProvidersResponse:
        """List all providers"""
        return self._get(
            "/config/providers",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppProvidersResponse,
        )

    def skills(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List[Skill]:
        """Get a list of all available skills in the OpenCode system."""
        return self._get(
            "/skill",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "directory": directory,
                        "workspace": workspace,
                    },
                    AppSkillsParams,
                ),
            ),
            cast_to=List[Skill],
        )


class AsyncAppResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAppResourceWithRawResponse:
        return AsyncAppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAppResourceWithStreamingResponse:
        return AsyncAppResourceWithStreamingResponse(self)

    async def agents(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List[Agent]:
        """Get a list of all available AI agents in the OpenCode system."""
        return await self._get(
            "/agent",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "directory": directory,
                        "workspace": workspace,
                    },
                    AppAgentsParams,
                ),
            ),
            cast_to=List[Agent],
        )

    async def log(
        self,
        *,
        level: Literal["debug", "info", "error", "warn"],
        message: str,
        service: str,
        extra: Dict[str, object] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AppLogResponse:
        """
        Write a log entry to the server logs

        Args:
          level: Log level

          message: Log message

          service: Service name for the log entry

          extra: Additional metadata for the log entry

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/log",
            body=await async_maybe_transform(
                {
                    "level": level,
                    "message": message,
                    "service": service,
                    "extra": extra,
                },
                AppLogParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppLogResponse,
        )

    async def providers(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> AppProvidersResponse:
        """List all providers"""
        return await self._get(
            "/config/providers",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppProvidersResponse,
        )

    async def skills(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List[Skill]:
        """Get a list of all available skills in the OpenCode system."""
        return await self._get(
            "/skill",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "directory": directory,
                        "workspace": workspace,
                    },
                    AppSkillsParams,
                ),
            ),
            cast_to=List[Skill],
        )


class AppResourceWithRawResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.agents = to_raw_response_wrapper(
            app.agents,
        )
        self.log = to_raw_response_wrapper(
            app.log,
        )
        self.providers = to_raw_response_wrapper(
            app.providers,
        )
        self.skills = to_raw_response_wrapper(
            app.skills,
        )


class AsyncAppResourceWithRawResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.agents = async_to_raw_response_wrapper(
            app.agents,
        )
        self.log = async_to_raw_response_wrapper(
            app.log,
        )
        self.providers = async_to_raw_response_wrapper(
            app.providers,
        )
        self.skills = async_to_raw_response_wrapper(
            app.skills,
        )


class AppResourceWithStreamingResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.agents = to_streamed_response_wrapper(
            app.agents,
        )
        self.log = to_streamed_response_wrapper(
            app.log,
        )
        self.providers = to_streamed_response_wrapper(
            app.providers,
        )
        self.skills = to_streamed_response_wrapper(
            app.skills,
        )


class AsyncAppResourceWithStreamingResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.agents = async_to_streamed_response_wrapper(
            app.agents,
        )
        self.log = async_to_streamed_response_wrapper(
            app.log,
        )
        self.providers = async_to_streamed_response_wrapper(
            app.providers,
        )
        self.skills = async_to_streamed_response_wrapper(
            app.skills,
        )

from typing import TypedDict


class AppAgentsParams(TypedDict, total=False):
    directory: str

    workspace: str


class AppSkillsParams(TypedDict, total=False):
    directory: str

    workspace: str
