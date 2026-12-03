# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["KindListParams"]


class KindListParams(TypedDict, total=False):
    limit: int
    """Maximum number of kinds to return: 1 to 200. Default 50."""

    starting_after: Annotated[str, PropertyInfo(alias="startingAfter")]
    """Cursor: return kinds whose `name` sorts after this kind name."""
