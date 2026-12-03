# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["MemoryKind"]


class MemoryKind(BaseModel):
    """
    A kind is a named category of memory entry, such as `supplier-profile` or
    `invoice`. Each kind has numbered versions; a version fixes the attributes
    schema and the file rule of the entries saved under it. Kind names are
    unique in an environment.
    """

    id: str
    """Unique identifier of the kind (`mknd_...`)."""

    created_at: datetime = FieldInfo(alias="createdAt")
    """The date and time the kind was created."""

    latest_version_num: int = FieldInfo(alias="latestVersionNum")
    """Number of the newest version of the kind. Version numbers start at 1."""

    name: str
    """Name of the kind: 1 to 128 letters, digits, underscores, or hyphens.

    Unique in the environment.
    """

    updated_at: datetime = FieldInfo(alias="updatedAt")
    """The date and time the kind was last updated."""
