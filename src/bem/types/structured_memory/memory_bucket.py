# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["MemoryBucket"]


class MemoryBucket(BaseModel):
    """
    A bucket holds memory entries under a key you choose, for example one bucket
    per supplier or per claim. Bucket keys are unique among the live buckets of
    an environment.
    """

    id: str
    """Unique identifier of the bucket (`mbkt_...`)."""

    created_at: datetime = FieldInfo(alias="createdAt")
    """The date and time the bucket was created."""

    key: str
    """Key of the bucket: 1 to 128 letters, digits, underscores, or hyphens.

    Unique among the live buckets of the environment.
    """

    updated_at: datetime = FieldInfo(alias="updatedAt")
    """The date and time the bucket was last updated."""

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)
    """Human-readable name of the bucket. Omitted when the bucket has none."""
