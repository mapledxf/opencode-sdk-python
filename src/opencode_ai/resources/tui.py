
from __future__ import annotations

from typing import Any, Dict, Literal

import httpx

from .._models import BaseModel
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
from .._base_client import make_request_options
from ..types.tui_open_help_response import TuiOpenHelpResponse
from ..types.tui_append_prompt_response import TuiAppendPromptResponse

__all__ = [
    "TuiResource",
    "AsyncTuiResource",
    "TuiControlResource",
    "AsyncTuiControlResource",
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


class TuiControlResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TuiControlResourceWithRawResponse:
        return TuiControlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TuiControlResourceWithStreamingResponse:
        return TuiControlResourceWithStreamingResponse(self)

    def next(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "TuiControlNextResponse":
        return self._get(
            "/tui/control/next",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiControlNextResponse,
        )

    def response(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body: Dict[str, Any] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "TuiControlResponseResponse":
        return self._post(
            "/tui/control/response",
            body=maybe_transform({"body": body}, TuiControlResponseParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiControlResponseResponse,
        )


class AsyncTuiControlResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTuiControlResourceWithRawResponse:
        return AsyncTuiControlResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTuiControlResourceWithStreamingResponse:
        return AsyncTuiControlResourceWithStreamingResponse(self)

    async def next(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "TuiControlNextResponse":
        return await self._get(
            "/tui/control/next",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiControlNextResponse,
        )

    async def response(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        body: Dict[str, Any] | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "TuiControlResponseResponse":
        return await self._post(
            "/tui/control/response",
            body=await async_maybe_transform({"body": body}, TuiControlResponseParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiControlResponseResponse,
        )


class TuiControlResourceWithRawResponse:
    def __init__(self, control: TuiControlResource) -> None:
        self._control = control

        self.next = to_raw_response_wrapper(control.next)
        self.response = to_raw_response_wrapper(control.response)


class AsyncTuiControlResourceWithRawResponse:
    def __init__(self, control: AsyncTuiControlResource) -> None:
        self._control = control

        self.next = async_to_raw_response_wrapper(control.next)
        self.response = async_to_raw_response_wrapper(control.response)


class TuiControlResourceWithStreamingResponse:
    def __init__(self, control: TuiControlResource) -> None:
        self._control = control


class AsyncTuiControlResourceWithStreamingResponse:
    def __init__(self, control: AsyncTuiControlResource) -> None:
        self._control = control


class TuiResource(SyncAPIResource):
    control: TuiControlResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.control = TuiControlResource(client)

    @cached_property
    def with_raw_response(self) -> TuiResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sst/opencode-sdk-python#accessing-raw-response-data-eg-headers
        """
        return TuiResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TuiResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sst/opencode-sdk-python#with_streaming_response
        """
        return TuiResourceWithStreamingResponse(self)

    def append_prompt(
        self,
        *,
        text: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> TuiAppendPromptResponse:
        """
        Append prompt to the TUI

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/tui/append-prompt",
            body=maybe_transform({"text": text}, TuiAppendPromptParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiAppendPromptResponse,
        )

    def open_help(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> TuiOpenHelpResponse:
        """Open the help dialog"""
        return self._post(
            "/tui/open-help",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiOpenHelpResponse,
        )

    def open_sessions(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the session dialog."""
        return self._post(
            "/tui/open-sessions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def open_themes(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the theme dialog."""
        return self._post(
            "/tui/open-themes",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def open_models(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the model dialog."""
        return self._post(
            "/tui/open-models",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def submit_prompt(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Submit the prompt."""
        return self._post(
            "/tui/submit-prompt",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def clear_prompt(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Clear the prompt."""
        return self._post(
            "/tui/clear-prompt",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def execute_command(
        self,
        *,
        command: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Execute a TUI command."""
        return self._post(
            "/tui/execute-command",
            body=maybe_transform({"command": command}, TuiExecuteCommandParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def show_toast(
        self,
        *,
        message: str | NotGiven = NOT_GIVEN,
        variant: Literal["info", "success", "warning", "error"],
        title: str | NotGiven = NOT_GIVEN,
        duration: int | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Show a toast notification in the TUI."""
        return self._post(
            "/tui/show-toast",
            body=maybe_transform(
                {
                    "title": title,
                    "message": message,
                    "variant": variant,
                    "duration": duration,
                },
                TuiShowToastParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def publish(
        self,
        *,
        body: Dict[str, Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Publish a TUI event."""
        return self._post(
            "/tui/publish",
            body=maybe_transform({"body": body}, TuiPublishParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    def select_session(
        self,
        *,
        session_id: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Navigate the TUI to display the specified session."""
        return self._post(
            "/tui/select-session",
            body=maybe_transform({"sessionID": session_id}, TuiSelectSessionParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class AsyncTuiResource(AsyncAPIResource):
    control: AsyncTuiControlResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.control = AsyncTuiControlResource(client)

    @cached_property
    def with_raw_response(self) -> AsyncTuiResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sst/opencode-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTuiResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTuiResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sst/opencode-sdk-python#with_streaming_response
        """
        return AsyncTuiResourceWithStreamingResponse(self)

    async def append_prompt(
        self,
        *,
        text: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> TuiAppendPromptResponse:
        """
        Append prompt to the TUI

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/tui/append-prompt",
            body=await async_maybe_transform({"text": text}, TuiAppendPromptParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiAppendPromptResponse,
        )

    async def open_help(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> TuiOpenHelpResponse:
        """Open the help dialog"""
        return await self._post(
            "/tui/open-help",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=TuiOpenHelpResponse,
        )

    async def open_sessions(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the session dialog."""
        return await self._post(
            "/tui/open-sessions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def open_themes(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the theme dialog."""
        return await self._post(
            "/tui/open-themes",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def open_models(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Open the model dialog."""
        return await self._post(
            "/tui/open-models",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def submit_prompt(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Submit the prompt."""
        return await self._post(
            "/tui/submit-prompt",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def clear_prompt(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Clear the prompt."""
        return await self._post(
            "/tui/clear-prompt",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def execute_command(
        self,
        *,
        command: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Execute a TUI command."""
        return await self._post(
            "/tui/execute-command",
            body=await async_maybe_transform({"command": command}, TuiExecuteCommandParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def show_toast(
        self,
        *,
        message: str,
        variant: Literal["info", "success", "warning", "error"],
        title: str | NotGiven = NOT_GIVEN,
        duration: int | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Show a toast notification in the TUI."""
        return await self._post(
            "/tui/show-toast",
            body=await async_maybe_transform(
                {
                    "title": title,
                    "message": message,
                    "variant": variant,
                    "duration": duration,
                },
                TuiShowToastParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def publish(
        self,
        *,
        body: Dict[str, Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Publish a TUI event."""
        return await self._post(
            "/tui/publish",
            body=await async_maybe_transform({"body": body}, TuiPublishParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )

    async def select_session(
        self,
        *,
        session_id: str,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> bool:
        """Navigate the TUI to display the specified session."""
        return await self._post(
            "/tui/select-session",
            body=await async_maybe_transform({"sessionID": session_id}, TuiSelectSessionParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=bool,
        )


class TuiResourceWithRawResponse:
    def __init__(self, tui: TuiResource) -> None:
        self._tui = tui

        self.control = TuiControlResourceWithRawResponse(tui.control)
        self.append_prompt = to_raw_response_wrapper(
            tui.append_prompt,
        )
        self.open_help = to_raw_response_wrapper(
            tui.open_help,
        )
        self.open_sessions = to_raw_response_wrapper(
            tui.open_sessions,
        )
        self.open_themes = to_raw_response_wrapper(
            tui.open_themes,
        )
        self.open_models = to_raw_response_wrapper(
            tui.open_models,
        )
        self.submit_prompt = to_raw_response_wrapper(
            tui.submit_prompt,
        )
        self.clear_prompt = to_raw_response_wrapper(
            tui.clear_prompt,
        )
        self.execute_command = to_raw_response_wrapper(
            tui.execute_command,
        )
        self.show_toast = to_raw_response_wrapper(
            tui.show_toast,
        )
        self.publish = to_raw_response_wrapper(
            tui.publish,
        )
        self.select_session = to_raw_response_wrapper(
            tui.select_session,
        )


class AsyncTuiResourceWithRawResponse:
    def __init__(self, tui: AsyncTuiResource) -> None:
        self._tui = tui

        self.control = AsyncTuiControlResourceWithRawResponse(tui.control)
        self.append_prompt = async_to_raw_response_wrapper(
            tui.append_prompt,
        )
        self.open_help = async_to_raw_response_wrapper(
            tui.open_help,
        )
        self.open_sessions = async_to_raw_response_wrapper(
            tui.open_sessions,
        )
        self.open_themes = async_to_raw_response_wrapper(
            tui.open_themes,
        )
        self.open_models = async_to_raw_response_wrapper(
            tui.open_models,
        )
        self.submit_prompt = async_to_raw_response_wrapper(
            tui.submit_prompt,
        )
        self.clear_prompt = async_to_raw_response_wrapper(
            tui.clear_prompt,
        )
        self.execute_command = async_to_raw_response_wrapper(
            tui.execute_command,
        )
        self.show_toast = async_to_raw_response_wrapper(
            tui.show_toast,
        )
        self.publish = async_to_raw_response_wrapper(
            tui.publish,
        )
        self.select_session = async_to_raw_response_wrapper(
            tui.select_session,
        )


class TuiResourceWithStreamingResponse:
    def __init__(self, tui: TuiResource) -> None:
        self._tui = tui

        self.control = TuiControlResourceWithStreamingResponse(tui.control)
        self.append_prompt = to_streamed_response_wrapper(
            tui.append_prompt,
        )
        self.open_help = to_streamed_response_wrapper(
            tui.open_help,
        )
        self.open_sessions = to_streamed_response_wrapper(
            tui.open_sessions,
        )
        self.open_themes = to_streamed_response_wrapper(
            tui.open_themes,
        )
        self.open_models = to_streamed_response_wrapper(
            tui.open_models,
        )
        self.submit_prompt = to_streamed_response_wrapper(
            tui.submit_prompt,
        )
        self.clear_prompt = to_streamed_response_wrapper(
            tui.clear_prompt,
        )
        self.execute_command = to_streamed_response_wrapper(
            tui.execute_command,
        )
        self.show_toast = to_streamed_response_wrapper(
            tui.show_toast,
        )
        self.publish = to_streamed_response_wrapper(
            tui.publish,
        )
        self.select_session = to_streamed_response_wrapper(
            tui.select_session,
        )


class AsyncTuiResourceWithStreamingResponse:
    def __init__(self, tui: AsyncTuiResource) -> None:
        self._tui = tui

        self.control = AsyncTuiControlResourceWithStreamingResponse(tui.control)
        self.append_prompt = async_to_streamed_response_wrapper(
            tui.append_prompt,
        )
        self.open_help = async_to_streamed_response_wrapper(
            tui.open_help,
        )
        self.open_sessions = async_to_streamed_response_wrapper(
            tui.open_sessions,
        )
        self.open_themes = async_to_streamed_response_wrapper(
            tui.open_themes,
        )
        self.open_models = async_to_streamed_response_wrapper(
            tui.open_models,
        )
        self.submit_prompt = async_to_streamed_response_wrapper(
            tui.submit_prompt,
        )
        self.clear_prompt = async_to_streamed_response_wrapper(
            tui.clear_prompt,
        )
        self.execute_command = async_to_streamed_response_wrapper(
            tui.execute_command,
        )
        self.show_toast = async_to_streamed_response_wrapper(
            tui.show_toast,
        )
        self.publish = async_to_streamed_response_wrapper(
            tui.publish,
        )
        self.select_session = async_to_streamed_response_wrapper(
            tui.select_session,
        )


from typing import Any, Dict, Literal, TypedDict


class TuiAppendPromptParams(TypedDict, total=False):
    text: str


class TuiExecuteCommandParams(TypedDict, total=False):
    command: str


class TuiShowToastParams(TypedDict, total=False):
    title: str
    message: str
    variant: Literal["info", "success", "warning", "error"]
    duration: int


class TuiPublishParams(TypedDict, total=False):
    body: Dict[str, Any]


class TuiSelectSessionParams(TypedDict, total=False):
    sessionID: str


class TuiControlResponseParams(TypedDict, total=False):
    body: Dict[str, Any]


class TuiControlNextResponse(BaseModel):
    path: str | None = None
    body: object | None = None


class TuiControlResponseResponse(BaseModel):
    pass


class TuiControlCancelResponse(BaseModel):
    pass
