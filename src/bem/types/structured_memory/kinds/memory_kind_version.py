# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ...._models import BaseModel
from ..memory_kind_file_rule import MemoryKindFileRule

__all__ = ["MemoryKindVersion"]


class MemoryKindVersion(BaseModel):
    """One version of a kind.

    A version never changes after it is created: to
    change a kind's schema or file rule, create a new version.
    """

    id: str
    """Unique identifier of the kind version (`mkndv_...`)."""

    attributes_schema: object = FieldInfo(alias="attributesSchema")
    """
    JSON Schema that the `attributes` of every entry of this version match. Object
    keys come back in storage order, which can differ from the order they were sent.
    """

    created_at: datetime = FieldInfo(alias="createdAt")
    """The date and time the version was created."""

    kind_name: str = FieldInfo(alias="kindName")
    """Name of the kind this version belongs to."""

    version_num: int = FieldInfo(alias="versionNum")
    """Number of this version within its kind. Starts at 1."""

    file: Optional[MemoryKindFileRule] = None
    """File rule of this version. Omitted when entries of this version hold no file."""
