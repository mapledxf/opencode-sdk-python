from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..._base_client import SyncAPIClient, AsyncAPIClient

from ._core import (
    SessionResource,
    AsyncSessionResource,
    SessionResourceWithRawResponse,
    AsyncSessionResourceWithRawResponse,
    SessionResourceWithStreamingResponse,
    AsyncSessionResourceWithStreamingResponse,
)
from ._control import (
    SessionControlResource,
    AsyncSessionControlResource,
    SessionControlResourceWithRawResponse,
    AsyncSessionControlResourceWithRawResponse,
)
from ._session import (
    SessionItemResource,
    AsyncSessionItemResource,
    SessionItemResourceWithRawResponse,
    AsyncSessionItemResourceWithRawResponse,
)
from ._messages import (
    SessionMessagesResource,
    AsyncSessionMessagesResource,
    SessionMessagesResourceWithRawResponse,
    AsyncSessionMessagesResourceWithRawResponse,
)
from ._execution import (
    SessionExecutionResource,
    AsyncSessionExecutionResource,
    SessionExecutionResourceWithRawResponse,
    AsyncSessionExecutionResourceWithRawResponse,
    SessionExecutionResourceWithStreamingResponse,
    AsyncSessionExecutionResourceWithStreamingResponse,
)
from ._lifecycle import (
    SessionLifecycleResource,
    AsyncSessionLifecycleResource,
    SessionLifecycleResourceWithRawResponse,
    AsyncSessionLifecycleResourceWithRawResponse,
)

__all__ = [
    "Session",
    "AsyncSession",
    "SessionResource",
    "AsyncSession",
    "SessionResource",
    "AsyncSessionResource",
    "SessionResourceWithRawResponse",
    "AsyncSessionResourceWithRawResponse",
    "SessionResourceWithStreamingResponse",
    "AsyncSessionResourceWithStreamingResponse",
    "SessionItemResource",
    "AsyncSessionItemResource",
    "SessionItemResourceWithRawResponse",
    "AsyncSessionItemResourceWithRawResponse",
    "SessionMessagesResource",
    "AsyncSessionMessagesResource",
    "SessionMessagesResourceWithRawResponse",
    "AsyncSessionMessagesResourceWithRawResponse",
    "SessionExecutionResource",
    "AsyncSessionExecutionResource",
    "SessionExecutionResourceWithRawResponse",
    "AsyncSessionExecutionResourceWithRawResponse",
    "SessionExecutionResourceWithStreamingResponse",
    "AsyncSessionExecutionResourceWithStreamingResponse",
    "SessionControlResource",
    "AsyncSessionControlResource",
    "SessionControlResourceWithRawResponse",
    "AsyncSessionControlResourceWithRawResponse",
    "SessionLifecycleResource",
    "AsyncSessionLifecycleResource",
    "SessionLifecycleResourceWithRawResponse",
    "AsyncSessionLifecycleResourceWithRawResponse",
]


def Session(client: "SyncAPIClient") -> "SessionResource":
    from ._control import SessionControlResource
    from ._session import SessionItemResource
    from ._messages import SessionMessagesResource
    from ._execution import SessionExecutionResource
    from ._lifecycle import SessionLifecycleResource

    core = SessionResource(client)

    item = SessionItemResource(core)
    messages = SessionMessagesResource(core)
    execution = SessionExecutionResource(core)
    control = SessionControlResource(core)
    lifecycle = SessionLifecycleResource(core)

    core.session = item
    core.messages = messages
    core.execution = execution
    core.control = control
    core.lifecycle = lifecycle

    return core


def AsyncSession(client: "AsyncAPIClient") -> "AsyncSessionResource":
    from ._control import AsyncSessionControlResource
    from ._session import AsyncSessionItemResource
    from ._messages import AsyncSessionMessagesResource
    from ._execution import AsyncSessionExecutionResource
    from ._lifecycle import AsyncSessionLifecycleResource

    core = AsyncSessionResource(client)

    item = AsyncSessionItemResource(core)
    messages = AsyncSessionMessagesResource(core)
    execution = AsyncSessionExecutionResource(core)
    control = AsyncSessionControlResource(core)
    lifecycle = AsyncSessionLifecycleResource(core)

    core.session = item
    core.messages = messages
    core.execution = execution
    core.control = control
    core.lifecycle = lifecycle

    return core
