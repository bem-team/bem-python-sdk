# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["BucketListParams"]


class BucketListParams(TypedDict, total=False):
    ending_before: Annotated[str, PropertyInfo(alias="endingBefore")]
    """Cursor: return buckets whose `key` sorts before this bucket key."""

    limit: int
    """Maximum number of buckets to return: 1 to 200. Default 50."""

    starting_after: Annotated[str, PropertyInfo(alias="startingAfter")]
    """Cursor: return buckets whose `key` sorts after this bucket key."""
