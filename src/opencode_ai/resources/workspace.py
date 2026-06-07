from __future__ import annotations

from typing import Any, List
from typing_extensions import TypeAlias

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
from ..types.empty_response import EmptyResponse

__all__ = ["WorkspaceResource", "AsyncWorkspaceResource"]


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


class WorkspaceResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> WorkspaceResourceWithRawResponse:
        return WorkspaceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WorkspaceResourceWithStreamingResponse:
        return WorkspaceResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List["WorkspaceItem"]:
        return self._get(
            "/experimental/workspace",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceListResponse,
        )

    def create(
        self,
        *,
        id: str,
        type: str,
        branch: str | NotGiven = NOT_GIVEN,
        extra: Any | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "WorkspaceItem":
        return self._post(
            "/experimental/workspace",
            body=maybe_transform(
                {
                    "id": id,
                    "type": type,
                    "branch": branch,
                    "extra": extra,
                },
                WorkspaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceItem,
        )

    def sync_list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        self._post(
            "/experimental/workspace/sync-list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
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
    ) -> List["WorkspaceStatusItem"]:
        return self._get(
            "/experimental/workspace/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceStatusResponse,
        )

    def remove(
        self,
        workspace_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        self._delete(
            f"/experimental/workspace/{workspace_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=None,
        )

    def warp(
        self,
        *,
        id: str | None,
        session_id: str,
        copy_changes: bool | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        self._post(
            "/experimental/workspace/warp",
            body=maybe_transform(
                {
                    "id": id,
                    "sessionID": session_id,
                    "copyChanges": copy_changes,
                },
                WorkspaceWarpParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )


class AsyncWorkspaceResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncWorkspaceResourceWithRawResponse:
        return AsyncWorkspaceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWorkspaceResourceWithStreamingResponse:
        return AsyncWorkspaceResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> List["WorkspaceItem"]:
        return await self._get(
            "/experimental/workspace",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceListResponse,
        )

    async def create(
        self,
        *,
        id: str,
        type: str,
        branch: str | NotGiven = NOT_GIVEN,
        extra: Any | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> "WorkspaceItem":
        return await self._post(
            "/experimental/workspace",
            body=await async_maybe_transform(
                {
                    "id": id,
                    "type": type,
                    "branch": branch,
                    "extra": extra,
                },
                WorkspaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceItem,
        )

    async def sync_list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        await self._post(
            "/experimental/workspace/sync-list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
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
    ) -> List["WorkspaceStatusItem"]:
        return await self._get(
            "/experimental/workspace/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=WorkspaceStatusResponse,
        )

    async def remove(
        self,
        workspace_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not workspace_id:
            raise ValueError(f"Expected a non-empty value for `workspace_id` but received {workspace_id!r}")
        await self._delete(
            f"/experimental/workspace/{workspace_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=None,
        )

    async def warp(
        self,
        *,
        id: str | None,
        session_id: str,
        copy_changes: bool | NotGiven = NOT_GIVEN,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = NOT_GIVEN,
    ) -> None:
        await self._post(
            "/experimental/workspace/warp",
            body=await async_maybe_transform(
                {
                    "id": id,
                    "sessionID": session_id,
                    "copyChanges": copy_changes,
                },
                WorkspaceWarpParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )


class WorkspaceResourceWithRawResponse:
    def __init__(self, workspace: WorkspaceResource) -> None:
        self._workspace = workspace

        self.list = to_raw_response_wrapper(workspace.list)
        self.create = to_raw_response_wrapper(workspace.create)
        self.sync_list = to_raw_response_wrapper(workspace.sync_list)
        self.status = to_raw_response_wrapper(workspace.status)
        self.remove = to_raw_response_wrapper(workspace.remove)
        self.warp = to_raw_response_wrapper(workspace.warp)


class AsyncWorkspaceResourceWithRawResponse:
    def __init__(self, workspace: AsyncWorkspaceResource) -> None:
        self._workspace = workspace

        self.list = async_to_raw_response_wrapper(workspace.list)
        self.create = async_to_raw_response_wrapper(workspace.create)
        self.sync_list = async_to_raw_response_wrapper(workspace.sync_list)
        self.status = async_to_raw_response_wrapper(workspace.status)
        self.remove = async_to_raw_response_wrapper(workspace.remove)
        self.warp = async_to_raw_response_wrapper(workspace.warp)


class WorkspaceResourceWithStreamingResponse:
    def __init__(self, workspace: WorkspaceResource) -> None:
        self._workspace = workspace


class AsyncWorkspaceResourceWithStreamingResponse:
    def __init__(self, workspace: AsyncWorkspaceResource) -> None:
        self._workspace = workspace


from typing import Literal, TypedDict


class WorkspaceCreateParams(TypedDict, total=False):
    id: str
    type: str
    branch: str
    extra: Any


class WorkspaceItem(BaseModel):
    id: str | None = None
    type: str | None = None
    name: str | None = None
    branch: str | None = None
    directory: str | None = None
    extra: Any | None = None
    project_id: str | None = None
    time_used: str | float | None = None


class WorkspaceStatusItem(BaseModel):
    workspace_id: str | None = None
    status: str | None = None


WorkspaceListResponse: TypeAlias = list[WorkspaceItem]
WorkspaceStatusResponse: TypeAlias = list[WorkspaceStatusItem]


class WorkspaceWarpParams(TypedDict, total=False):
    id: str | None
    sessionID: str
    copyChanges: bool
