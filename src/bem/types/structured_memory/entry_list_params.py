# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["EntryListParams"]


class EntryListParams(TypedDict, total=False):
    bucket_key: Required[Annotated[str, PropertyInfo(alias="bucketKey")]]

    ending_before: Annotated[str, PropertyInfo(alias="endingBefore")]
    """Cursor: return entries whose `key` sorts before this entry key."""

    limit: int
    """Maximum number of entries to return: 1 to 100. Default 50."""

    starting_after: Annotated[str, PropertyInfo(alias="startingAfter")]
    """Cursor: return entries whose `key` sorts after this entry key."""
