from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Iterable

import httpx

from ._base import _build_query
from ..._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.session_response import (
    SessionShellResponse,
    SessionPromptResponse,
    SessionCommandResponse,
    SessionPromptAsyncResponse,
)

if TYPE_CHECKING:
    from ._core import SessionResource, AsyncSessionResource

__all__ = [
    "SessionExecutionResource",
    "AsyncSessionExecutionResource",
]


class SessionExecutionResource(SyncAPIResource):
    def __init__(self, session: "SessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> SessionExecutionResourceWithRawResponse:
        return SessionExecutionResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SessionExecutionResourceWithStreamingResponse:
        return SessionExecutionResourceWithStreamingResponse(self)

    def prompt(
        self,
        session_id: str,
        *,
        model: Any,
        parts: Iterable[Any],
        message_id: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        no_reply: bool | NotGiven = NOT_GIVEN,
        tools: Dict[str, bool] | NotGiven = NOT_GIVEN,
        format: str | NotGiven = NOT_GIVEN,
        system: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionPromptResponse:
        from ...types import session_prompt_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/message",
            body=maybe_transform(
                {
                    "model": model,
                    "parts": parts,
                    "message_id": message_id,
                    "agent": agent,
                    "no_reply": no_reply,
                    "tools": tools,
                    "format": format,
                    "system": system,
                    "variant": variant,
                },
                session_prompt_params.SessionPromptParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionPromptResponse,
        )

    def prompt_async(
        self,
        session_id: str,
        *,
        model: Any,
        parts: Iterable[Any],
        message_id: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        no_reply: bool | NotGiven = NOT_GIVEN,
        tools: Dict[str, bool] | NotGiven = NOT_GIVEN,
        format: str | NotGiven = NOT_GIVEN,
        system: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionPromptAsyncResponse:
        from ...types import session_prompt_async_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/prompt_async",
            body=maybe_transform(
                {
                    "model": model,
                    "parts": parts,
                    "message_id": message_id,
                    "agent": agent,
                    "no_reply": no_reply,
                    "tools": tools,
                    "format": format,
                    "system": system,
                    "variant": variant,
                },
                session_prompt_async_params.SessionPromptAsyncParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionPromptAsyncResponse,
        )

    def command(
        self,
        session_id: str,
        *,
        command: str,
        arguments: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        model: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        parts: Iterable[Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionCommandResponse:
        from ...types import session_command_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/command",
            body=maybe_transform(
                {
                    "command": command,
                    "arguments": arguments,
                    "agent": agent,
                    "model": model,
                    "variant": variant,
                    "message_id": message_id,
                    "parts": parts,
                },
                session_command_params.SessionCommandParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionCommandResponse,
        )

    def shell(
        self,
        session_id: str,
        *,
        command: str,
        agent: str | NotGiven = NOT_GIVEN,
        model: Any | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionShellResponse:
        from ...types import session_shell_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._session._post(
            f"/session/{session_id}/shell",
            body=maybe_transform(
                {
                    "command": command,
                    "agent": agent,
                    "model": model,
                    "message_id": message_id,
                },
                session_shell_params.SessionShellParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionShellResponse,
        )


class AsyncSessionExecutionResource(AsyncAPIResource):
    def __init__(self, session: "AsyncSessionResource") -> None:
        self._session = session

    @cached_property
    def with_raw_response(self) -> AsyncSessionExecutionResourceWithRawResponse:
        return AsyncSessionExecutionResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSessionExecutionResourceWithStreamingResponse:
        return AsyncSessionExecutionResourceWithStreamingResponse(self)

    async def prompt(
        self,
        session_id: str,
        *,
        model: Any,
        parts: Iterable[Any],
        message_id: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        no_reply: bool | NotGiven = NOT_GIVEN,
        tools: Dict[str, bool] | NotGiven = NOT_GIVEN,
        format: str | NotGiven = NOT_GIVEN,
        system: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionPromptResponse:
        from ...types import session_prompt_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/message",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "parts": parts,
                    "message_id": message_id,
                    "agent": agent,
                    "no_reply": no_reply,
                    "tools": tools,
                    "format": format,
                    "system": system,
                    "variant": variant,
                },
                session_prompt_params.SessionPromptParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionPromptResponse,
        )

    async def prompt_async(
        self,
        session_id: str,
        *,
        model: Any,
        parts: Iterable[Any],
        message_id: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        no_reply: bool | NotGiven = NOT_GIVEN,
        tools: Dict[str, bool] | NotGiven = NOT_GIVEN,
        format: str | NotGiven = NOT_GIVEN,
        system: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionPromptAsyncResponse:
        from ...types import session_prompt_async_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/prompt_async",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "parts": parts,
                    "message_id": message_id,
                    "agent": agent,
                    "no_reply": no_reply,
                    "tools": tools,
                    "format": format,
                    "system": system,
                    "variant": variant,
                },
                session_prompt_async_params.SessionPromptAsyncParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionPromptAsyncResponse,
        )

    async def command(
        self,
        session_id: str,
        *,
        command: str,
        arguments: str | NotGiven = NOT_GIVEN,
        agent: str | NotGiven = NOT_GIVEN,
        model: str | NotGiven = NOT_GIVEN,
        variant: str | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        parts: Iterable[Any] | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionCommandResponse:
        from ...types import session_command_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/command",
            body=await async_maybe_transform(
                {
                    "command": command,
                    "arguments": arguments,
                    "agent": agent,
                    "model": model,
                    "variant": variant,
                    "message_id": message_id,
                    "parts": parts,
                },
                session_command_params.SessionCommandParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionCommandResponse,
        )

    async def shell(
        self,
        session_id: str,
        *,
        command: str,
        agent: str | NotGiven = NOT_GIVEN,
        model: Any | NotGiven = NOT_GIVEN,
        message_id: str | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> SessionShellResponse:
        from ...types import session_shell_params

        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._session._post(
            f"/session/{session_id}/shell",
            body=await async_maybe_transform(
                {
                    "command": command,
                    "agent": agent,
                    "model": model,
                    "message_id": message_id,
                },
                session_shell_params.SessionShellParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=SessionShellResponse,
        )


class SessionExecutionResourceWithRawResponse:
    def __init__(self, execution: SessionExecutionResource) -> None:
        self._execution = execution

        self.prompt = to_raw_response_wrapper(execution.prompt)
        self.prompt_async = to_raw_response_wrapper(execution.prompt_async)
        self.command = to_raw_response_wrapper(execution.command)
        self.shell = to_raw_response_wrapper(execution.shell)


class AsyncSessionExecutionResourceWithRawResponse:
    def __init__(self, execution: AsyncSessionExecutionResource) -> None:
        self._execution = execution

        self.prompt = async_to_raw_response_wrapper(execution.prompt)
        self.prompt_async = async_to_raw_response_wrapper(execution.prompt_async)
        self.command = async_to_raw_response_wrapper(execution.command)
        self.shell = async_to_raw_response_wrapper(execution.shell)


class SessionExecutionResourceWithStreamingResponse:
    def __init__(self, execution: SessionExecutionResource) -> None:
        self._execution = execution

        self.prompt = to_streamed_response_wrapper(execution.prompt)
        self.prompt_async = to_streamed_response_wrapper(execution.prompt_async)
        self.command = to_streamed_response_wrapper(execution.command)
        self.shell = to_streamed_response_wrapper(execution.shell)


class AsyncSessionExecutionResourceWithStreamingResponse:
    def __init__(self, execution: AsyncSessionExecutionResource) -> None:
        self._execution = execution

        self.prompt = async_to_streamed_response_wrapper(execution.prompt)
        self.prompt_async = async_to_streamed_response_wrapper(execution.prompt_async)
        self.command = async_to_streamed_response_wrapper(execution.command)
        self.shell = async_to_streamed_response_wrapper(execution.shell)
