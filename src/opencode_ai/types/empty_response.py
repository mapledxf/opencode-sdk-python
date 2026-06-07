from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["EmptyResponse"]


class EmptyResponse(TypedDict, total=True):
    """Response type for 204 No Content endpoints.

    Matches the JS SDK pattern where void endpoints have explicit response types:
    ```typescript
    export type V2SessionCompactResponses = { 204: void }
    ```
    """

    pass
