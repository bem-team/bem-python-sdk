# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["BucketCreateParams"]


class BucketCreateParams(TypedDict, total=False):
    key: Required[str]
    """Key of the bucket: 1 to 128 letters, digits, underscores, or hyphens.

    A live bucket with the same key returns `409` with `MEMORY_BUCKET_KEY_TAKEN`.
    """

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Optional human-readable name of the bucket."""
