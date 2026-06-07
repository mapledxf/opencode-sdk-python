from __future__ import annotations

from typing import Any
from typing_extensions import TypedDict

from .._types import NOT_GIVEN, Body, Query, Headers, NotGiven
from .._utils import is_given, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    async_to_raw_response_wrapper,
)
from .._base_client import make_request_options
from ..types.prompt import PromptInput
from ..types.v2_model import ModelV2ListResponse
from ..types.v2_session import (
    V2SessionMessage,
    V2SessionListResponse,
    V2SessionMessagesResponse,
)
from ..types.v2_provider import ProviderV2Info, ProviderV2ListResponse
from ..types.session_delivery import SessionDelivery
from ..types.empty_response import EmptyResponse

__all__ = [
    "V2Resource",
    "AsyncV2Resource",
    "V2SessionResource",
    "AsyncV2SessionResource",
    "V2ModelResource",
    "AsyncV2ModelResource",
    "V2ProviderResource",
    "AsyncV2ProviderResource",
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


class V2SessionResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> V2SessionResourceWithRawResponse:
        return V2SessionResourceWithRawResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        order: str | NotGiven = NOT_GIVEN,
        path: str | NotGiven = NOT_GIVEN,
        roots: bool | NotGiven = NOT_GIVEN,
        start: int | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionListResponse:
        return self._get(
            "/api/session",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    limit=limit,
                    order=order,
                    path=path,
                    roots=roots,
                    start=start,
                    search=search,
                    cursor=cursor,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionListResponse,
        )

    def prompt(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        prompt: PromptInput | NotGiven = NOT_GIVEN,
        delivery: SessionDelivery | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessage:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._post(
            f"/api/session/{session_id}/prompt",
            body=maybe_transform(
                {
                    "prompt": prompt,
                    "delivery": delivery,
                },
                V2SessionPromptParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessage,
        )

    def compact(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        self._post(
            f"/api/session/{session_id}/compact",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )

    def wait(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        self._post(
            f"/api/session/{session_id}/wait",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )

    def context(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._get(
            f"/api/session/{session_id}/context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessagesResponse,
        )

    def messages(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        order: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return self._get(
            f"/api/session/{session_id}/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    limit=limit,
                    order=order,
                    cursor=cursor,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessagesResponse,
        )


class AsyncV2SessionResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncV2SessionResourceWithRawResponse:
        return AsyncV2SessionResourceWithRawResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        order: str | NotGiven = NOT_GIVEN,
        path: str | NotGiven = NOT_GIVEN,
        roots: bool | NotGiven = NOT_GIVEN,
        start: int | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionListResponse:
        return await self._get(
            "/api/session",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    limit=limit,
                    order=order,
                    path=path,
                    roots=roots,
                    start=start,
                    search=search,
                    cursor=cursor,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionListResponse,
        )

    async def prompt(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        prompt: PromptInput | NotGiven = NOT_GIVEN,
        delivery: SessionDelivery | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessage:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._post(
            f"/api/session/{session_id}/prompt",
            body=await async_maybe_transform(
                {
                    "prompt": prompt,
                    "delivery": delivery,
                },
                V2SessionPromptParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessage,
        )

    async def compact(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        await self._post(
            f"/api/session/{session_id}/compact",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )

    async def wait(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> None:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        await self._post(
            f"/api/session/{session_id}/wait",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=EmptyResponse,
        )

    async def context(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._get(
            f"/api/session/{session_id}/context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessagesResponse,
        )

    async def messages(
        self,
        session_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        order: str | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> V2SessionMessagesResponse:
        if not session_id:
            raise ValueError(f"Expected a non-empty value for `session_id` but received {session_id!r}")
        return await self._get(
            f"/api/session/{session_id}/messages",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(
                    extra_query,
                    directory=directory,
                    workspace=workspace,
                    limit=limit,
                    order=order,
                    cursor=cursor,
                ),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=V2SessionMessagesResponse,
        )


class V2SessionResourceWithRawResponse:
    def __init__(self, session: V2SessionResource) -> None:
        self._session = session

        self.list = to_raw_response_wrapper(session.list)
        self.prompt = to_raw_response_wrapper(session.prompt)
        self.compact = to_raw_response_wrapper(session.compact)
        self.wait = to_raw_response_wrapper(session.wait)
        self.context = to_raw_response_wrapper(session.context)
        self.messages = to_raw_response_wrapper(session.messages)


class AsyncV2SessionResourceWithRawResponse:
    def __init__(self, session: AsyncV2SessionResource) -> None:
        self._session = session

        self.list = async_to_raw_response_wrapper(session.list)
        self.prompt = async_to_raw_response_wrapper(session.prompt)
        self.compact = async_to_raw_response_wrapper(session.compact)
        self.wait = async_to_raw_response_wrapper(session.wait)
        self.context = async_to_raw_response_wrapper(session.context)
        self.messages = async_to_raw_response_wrapper(session.messages)


class V2ModelResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> V2ModelResourceWithRawResponse:
        return V2ModelResourceWithRawResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ModelV2ListResponse:
        return self._get(
            "/api/model",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ModelV2ListResponse,
        )


class AsyncV2ModelResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncV2ModelResourceWithRawResponse:
        return AsyncV2ModelResourceWithRawResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ModelV2ListResponse:
        return await self._get(
            "/api/model",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ModelV2ListResponse,
        )


class V2ModelResourceWithRawResponse:
    def __init__(self, model: V2ModelResource) -> None:
        self._model = model

        self.list = to_raw_response_wrapper(model.list)


class AsyncV2ModelResourceWithRawResponse:
    def __init__(self, model: AsyncV2ModelResource) -> None:
        self._model = model

        self.list = async_to_raw_response_wrapper(model.list)


class V2ProviderResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> V2ProviderResourceWithRawResponse:
        return V2ProviderResourceWithRawResponse(self)

    def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ProviderV2ListResponse:
        return self._get(
            "/api/provider",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderV2ListResponse,
        )

    def get(
        self,
        provider_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ProviderV2Info:
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return self._get(
            f"/api/provider/{provider_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderV2Info,
        )


class AsyncV2ProviderResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncV2ProviderResourceWithRawResponse:
        return AsyncV2ProviderResourceWithRawResponse(self)

    async def list(
        self,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ProviderV2ListResponse:
        return await self._get(
            "/api/provider",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderV2ListResponse,
        )

    async def get(
        self,
        provider_id: str,
        *,
        directory: str | NotGiven = NOT_GIVEN,
        workspace: str | NotGiven = NOT_GIVEN,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Any | None | NotGiven = NOT_GIVEN,
    ) -> ProviderV2Info:
        if not provider_id:
            raise ValueError(f"Expected a non-empty value for `provider_id` but received {provider_id!r}")
        return await self._get(
            f"/api/provider/{provider_id}",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=_build_query(extra_query, directory=directory, workspace=workspace),
                extra_body=extra_body,
                timeout=timeout,
            ),
            cast_to=ProviderV2Info,
        )


class V2ProviderResourceWithRawResponse:
    def __init__(self, provider: V2ProviderResource) -> None:
        self._provider = provider

        self.list = to_raw_response_wrapper(provider.list)
        self.get = to_raw_response_wrapper(provider.get)


class AsyncV2ProviderResourceWithRawResponse:
    def __init__(self, provider: AsyncV2ProviderResource) -> None:
        self._provider = provider

        self.list = async_to_raw_response_wrapper(provider.list)
        self.get = async_to_raw_response_wrapper(provider.get)


class V2Resource(SyncAPIResource):
    session: V2SessionResource
    model: V2ModelResource
    provider: V2ProviderResource

    def __init__(self, client: "Opencode") -> None:
        super().__init__(client)
        self.session = V2SessionResource(client)
        self.model = V2ModelResource(client)
        self.provider = V2ProviderResource(client)


class AsyncV2Resource(AsyncAPIResource):
    session: AsyncV2SessionResource
    model: AsyncV2ModelResource
    provider: AsyncV2ProviderResource

    def __init__(self, client: "AsyncOpencode") -> None:
        super().__init__(client)
        self.session = AsyncV2SessionResource(client)
        self.model = AsyncV2ModelResource(client)
        self.provider = AsyncV2ProviderResource(client)


from ..types.prompt import PromptInput
from ..types.session_delivery import SessionDelivery


class V2SessionPromptParams(TypedDict, total=False):
    prompt: PromptInput
    delivery: SessionDelivery
