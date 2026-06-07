
from __future__ import annotations

import os
from typing import Any, Union, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    NOT_GIVEN,
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
)
from ._utils import is_given
from ._version import __version__
from .resources import (
    v2,
    app,
    lsp,
    mcp,
    pty,
    tui,
    vcs,
    auth,
    file,
    find,
    part,
    path,
    sync,
    tool,
    event,
    config,
    command,
    project,
    session,
    instance,
    provider,
    question,
    formatter,
    vcs_diff2,
    global_api,
    permission,
)
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

__all__ = [
    "Timeout",
    "Transport",
    "ProxiesTypes",
    "RequestOptions",
    "Opencode",
    "AsyncOpencode",
    "Client",
    "AsyncClient",
]


class Opencode(SyncAPIClient):
    event: event.EventResource
    app: app.AppResource
    auth: auth.AuthResource
    find: find.FindResource
    file: file.FileResource
    config: config.ConfigResource
    session: session.SessionResource
    tui: tui.TuiResource
    global_: global_api.GlobalResource
    pty: pty.PtyResource
    mcp: mcp.McpResource
    project: project.ProjectResource
    provider: provider.ProviderResource
    vcs: vcs.VcsResource
    tool: tool.ToolResource
    instance: instance.InstanceResource
    path: path.PathResource
    command: command.CommandResource
    lsp: lsp.LspResource
    formatter: formatter.FormatterResource
    v2: v2.V2Resource
    question: question.QuestionResource
    permission: permission.PermissionResource
    part: part.PartResource
    sync: sync.SyncResource
    with_raw_response: OpencodeWithRawResponse
    with_streaming_response: OpencodeWithStreamedResponse

    def __init__(
        self,
        *,
        base_url: str | httpx.URL | None = None,
        timeout: Union[float, Timeout, None, NotGiven] = NOT_GIVEN,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        http_client: httpx.Client | None = None,
        _strict_response_validation: bool = False,
    ) -> None:
        if base_url is None:
            base_url = os.environ.get("OPENCODE_BASE_URL")
        if base_url is None:
            base_url = f"http://localhost:54321"

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

        self._default_stream_cls = Stream

        self.event = event.EventResource(self)
        self.app = app.AppResource(self)
        self.auth = auth.AuthResource(self)
        self.find = find.FindResource(self)
        self.file = file.FileResource(self)
        self.config = config.ConfigResource(self)
        self.session = session.Session(self)
        self.tui = tui.TuiResource(self)
        self.global_ = global_api.GlobalResource(self)
        self.pty = pty.PtyResource(self)
        self.mcp = mcp.McpResource(self)
        self.project = project.ProjectResource(self)
        self.provider = provider.ProviderResource(self)
        self.vcs = vcs.VcsResource(self)
        self.vcs.diff2 = vcs_diff2.VcsDiff2Resource(self)
        self.tool = tool.ToolResource(self)
        self.instance = instance.InstanceResource(self)
        self.path = path.PathResource(self)
        self.command = command.CommandResource(self)
        self.lsp = lsp.LspResource(self)
        self.formatter = formatter.FormatterResource(self)
        self.v2 = v2.V2Resource(self)
        self.question = question.QuestionResource(self)
        self.permission = permission.PermissionResource(self)
        self.part = part.PartResource(self)
        self.sync = sync.SyncResource(self)
        self.with_raw_response = OpencodeWithRawResponse(self)
        self.with_streaming_response = OpencodeWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = NOT_GIVEN,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = NOT_GIVEN,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)
        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)
        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)
        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)
        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)
        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)
        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)
        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncOpencode(AsyncAPIClient):
    event: event.AsyncEventResource
    app: app.AsyncAppResource
    auth: auth.AsyncAuthResource
    find: find.AsyncFindResource
    file: file.AsyncFileResource
    config: config.AsyncConfigResource
    session: session.AsyncSessionResource
    tui: tui.AsyncTuiResource
    global_: global_api.AsyncGlobalResource
    pty: pty.AsyncPtyResource
    mcp: mcp.AsyncMcpResource
    project: project.AsyncProjectResource
    provider: provider.AsyncProviderResource
    vcs: vcs.AsyncVcsResource
    tool: tool.AsyncToolResource
    instance: instance.AsyncInstanceResource
    path: path.AsyncPathResource
    command: command.AsyncCommandResource
    lsp: lsp.AsyncLspResource
    formatter: formatter.AsyncFormatterResource
    v2: v2.AsyncV2Resource
    question: question.AsyncQuestionResource
    permission: permission.AsyncPermissionResource
    part: part.AsyncPartResource
    sync: sync.AsyncSyncResource
    with_raw_response: AsyncOpencodeWithRawResponse
    with_streaming_response: AsyncOpencodeWithStreamedResponse

    def __init__(
        self,
        *,
        base_url: str | httpx.URL | None = None,
        timeout: Union[float, Timeout, None, NotGiven] = NOT_GIVEN,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        http_client: httpx.AsyncClient | None = None,
        _strict_response_validation: bool = False,
    ) -> None:
        if base_url is None:
            base_url = os.environ.get("OPENCODE_BASE_URL")
        if base_url is None:
            base_url = f"http://localhost:54321"

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

        self._default_stream_cls = AsyncStream

        self.event = event.AsyncEventResource(self)
        self.app = app.AsyncAppResource(self)
        self.auth = auth.AsyncAuthResource(self)
        self.find = find.AsyncFindResource(self)
        self.file = file.AsyncFileResource(self)
        self.config = config.AsyncConfigResource(self)
        self.session = session.AsyncSession(self)
        self.tui = tui.AsyncTuiResource(self)
        self.global_ = global_api.AsyncGlobalResource(self)
        self.pty = pty.AsyncPtyResource(self)
        self.mcp = mcp.AsyncMcpResource(self)
        self.project = project.AsyncProjectResource(self)
        self.provider = provider.AsyncProviderResource(self)
        self.vcs = vcs.AsyncVcsResource(self)
        self.vcs.diff2 = vcs_diff2.AsyncVcsDiff2Resource(self)
        self.tool = tool.AsyncToolResource(self)
        self.instance = instance.AsyncInstanceResource(self)
        self.path = path.AsyncPathResource(self)
        self.command = command.AsyncCommandResource(self)
        self.lsp = lsp.AsyncLspResource(self)
        self.formatter = formatter.AsyncFormatterResource(self)
        self.v2 = v2.AsyncV2Resource(self)
        self.question = question.AsyncQuestionResource(self)
        self.permission = permission.AsyncPermissionResource(self)
        self.part = part.AsyncPartResource(self)
        self.sync = sync.AsyncSyncResource(self)
        self.with_raw_response = AsyncOpencodeWithRawResponse(self)
        self.with_streaming_response = AsyncOpencodeWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = NOT_GIVEN,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = NOT_GIVEN,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)
        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)
        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)
        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)
        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)
        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)
        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)
        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class OpencodeWithRawResponse:
    def __init__(self, client: Opencode) -> None:
        self.event = event.EventResourceWithRawResponse(client.event)
        self.app = app.AppResourceWithRawResponse(client.app)
        self.auth = auth.AuthResourceWithRawResponse(client.auth)
        self.find = find.FindResourceWithRawResponse(client.find)
        self.file = file.FileResourceWithRawResponse(client.file)
        self.config = config.ConfigResourceWithRawResponse(client.config)
        self.session = session.SessionResourceWithRawResponse(client.session)
        self.tui = tui.TuiResourceWithRawResponse(client.tui)
        self.global_ = global_api.GlobalResourceWithRawResponse(client.global_)
        self.pty = pty.PtyResourceWithRawResponse(client.pty)
        self.mcp = mcp.McpResourceWithRawResponse(client.mcp)
        self.project = project.ProjectResourceWithRawResponse(client.project)
        self.provider = provider.ProviderResourceWithRawResponse(client.provider)
        self.vcs = vcs.VcsResourceWithRawResponse(client.vcs)
        self.vcs.diff2 = vcs_diff2.VcsDiff2ResourceWithRawResponse(client.vcs.diff2)
        self.tool = tool.ToolResourceWithRawResponse(client.tool)
        self.instance = instance.InstanceResourceWithRawResponse(client.instance)
        self.path = path.PathResourceWithRawResponse(client.path)
        self.command = command.CommandResourceWithRawResponse(client.command)
        self.lsp = lsp.LspResourceWithRawResponse(client.lsp)
        self.formatter = formatter.FormatterResourceWithRawResponse(client.formatter)
        self.question = question.QuestionResourceWithRawResponse(client.question)
        self.permission = permission.PermissionResourceWithRawResponse(client.permission)
        self.part = part.PartResourceWithRawResponse(client.part)
        self.sync = sync.SyncResourceWithRawResponse(client.sync)


class AsyncOpencodeWithRawResponse:
    def __init__(self, client: AsyncOpencode) -> None:
        self.event = event.AsyncEventResourceWithRawResponse(client.event)
        self.app = app.AsyncAppResourceWithRawResponse(client.app)
        self.auth = auth.AsyncAuthResourceWithRawResponse(client.auth)
        self.find = find.AsyncFindResourceWithRawResponse(client.find)
        self.file = file.AsyncFileResourceWithRawResponse(client.file)
        self.config = config.AsyncConfigResourceWithRawResponse(client.config)
        self.session = session.AsyncSessionResourceWithRawResponse(client.session)
        self.tui = tui.AsyncTuiResourceWithRawResponse(client.tui)
        self.global_ = global_api.AsyncGlobalResourceWithRawResponse(client.global_)
        self.pty = pty.AsyncPtyResourceWithRawResponse(client.pty)
        self.mcp = mcp.AsyncMcpResourceWithRawResponse(client.mcp)
        self.project = project.AsyncProjectResourceWithRawResponse(client.project)
        self.provider = provider.AsyncProviderResourceWithRawResponse(client.provider)
        self.vcs = vcs.AsyncVcsResourceWithRawResponse(client.vcs)
        self.vcs.diff2 = vcs_diff2.AsyncVcsDiff2ResourceWithRawResponse(client.vcs.diff2)
        self.tool = tool.AsyncToolResourceWithRawResponse(client.tool)
        self.instance = instance.AsyncInstanceResourceWithRawResponse(client.instance)
        self.path = path.AsyncPathResourceWithRawResponse(client.path)
        self.command = command.AsyncCommandResourceWithRawResponse(client.command)
        self.lsp = lsp.AsyncLspResourceWithRawResponse(client.lsp)
        self.formatter = formatter.AsyncFormatterResourceWithRawResponse(client.formatter)
        self.question = question.AsyncQuestionResourceWithRawResponse(client.question)
        self.permission = permission.AsyncPermissionResourceWithRawResponse(client.permission)
        self.part = part.AsyncPartResourceWithRawResponse(client.part)
        self.sync = sync.AsyncSyncResourceWithRawResponse(client.sync)


class OpencodeWithStreamedResponse:
    def __init__(self, client: Opencode) -> None:
        self.event = event.EventResourceWithStreamingResponse(client.event)
        self.app = app.AppResourceWithStreamingResponse(client.app)
        self.auth = auth.AuthResourceWithStreamingResponse(client.auth)
        self.find = find.FindResourceWithStreamingResponse(client.find)
        self.file = file.FileResourceWithStreamingResponse(client.file)
        self.config = config.ConfigResourceWithStreamingResponse(client.config)
        self.session = session.SessionResourceWithStreamingResponse(client.session)
        self.tui = tui.TuiResourceWithStreamingResponse(client.tui)
        self.global_ = global_api.GlobalResourceWithStreamingResponse(client.global_)
        self.pty = pty.PtyResourceWithStreamingResponse(client.pty)
        self.mcp = mcp.McpResourceWithStreamingResponse(client.mcp)
        self.project = project.ProjectResourceWithStreamingResponse(client.project)
        self.provider = provider.ProviderResourceWithStreamingResponse(client.provider)
        self.vcs = vcs.VcsResourceWithStreamingResponse(client.vcs)
        self.vcs.diff2 = vcs_diff2.VcsDiff2ResourceWithStreamingResponse(client.vcs.diff2)
        self.tool = tool.ToolResourceWithStreamingResponse(client.tool)
        self.instance = instance.InstanceResourceWithStreamingResponse(client.instance)
        self.path = path.PathResourceWithStreamingResponse(client.path)
        self.command = command.CommandResourceWithStreamingResponse(client.command)
        self.lsp = lsp.LspResourceWithStreamingResponse(client.lsp)
        self.formatter = formatter.FormatterResourceWithStreamingResponse(client.formatter)


class AsyncOpencodeWithStreamedResponse:
    def __init__(self, client: AsyncOpencode) -> None:
        self.event = event.AsyncEventResourceWithStreamingResponse(client.event)
        self.app = app.AsyncAppResourceWithStreamingResponse(client.app)
        self.auth = auth.AsyncAuthResourceWithStreamingResponse(client.auth)
        self.find = find.AsyncFindResourceWithStreamingResponse(client.find)
        self.file = file.AsyncFileResourceWithStreamingResponse(client.file)
        self.config = config.AsyncConfigResourceWithStreamingResponse(client.config)
        self.session = session.AsyncSessionResourceWithStreamingResponse(client.session)
        self.tui = tui.AsyncTuiResourceWithStreamingResponse(client.tui)
        self.global_ = global_api.AsyncGlobalResourceWithStreamingResponse(client.global_)
        self.pty = pty.AsyncPtyResourceWithStreamingResponse(client.pty)
        self.mcp = mcp.AsyncMcpResourceWithStreamingResponse(client.mcp)
        self.project = project.AsyncProjectResourceWithStreamingResponse(client.project)
        self.provider = provider.AsyncProviderResourceWithStreamingResponse(client.provider)
        self.vcs = vcs.AsyncVcsResourceWithStreamingResponse(client.vcs)
        self.vcs.diff2 = vcs_diff2.AsyncVcsDiff2ResourceWithStreamingResponse(client.vcs.diff2)
        self.tool = tool.AsyncToolResourceWithStreamingResponse(client.tool)
        self.instance = instance.AsyncInstanceResourceWithStreamingResponse(client.instance)
        self.path = path.AsyncPathResourceWithStreamingResponse(client.path)
        self.command = command.AsyncCommandResourceWithStreamingResponse(client.command)
        self.lsp = lsp.AsyncLspResourceWithStreamingResponse(client.lsp)
        self.formatter = formatter.AsyncFormatterResourceWithStreamingResponse(client.formatter)


Client = Opencode

AsyncClient = AsyncOpencode
