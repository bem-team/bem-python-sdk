# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from ..memory_entry_file import MemoryEntryFile

__all__ = ["MemoryEntry"]


class MemoryEntry(BaseModel):
    """A live memory entry.

    An entry is identified by its bucket, its kind, and its
    key. Entries are write-once: no request changes a saved entry. To replace
    one, delete it and create it again.
    """

    id: str
    """Unique identifier of the entry (`ment_...`)."""

    attributes: object
    """Attributes of the entry.

    Object keys come back in storage order, which can differ from the order they
    were sent.
    """

    bucket_key: str = FieldInfo(alias="bucketKey")
    """Key of the bucket that holds the entry."""

    created_at: datetime = FieldInfo(alias="createdAt")
    """The date and time the entry was created."""

    key: str
    """
    Key of the entry: 1 to 256 letters, digits, underscores, hyphens, or periods,
    other than `.` and `..`.
    """

    kind_name: str = FieldInfo(alias="kindName")
    """Name of the entry's kind."""

    kind_version_num: int = FieldInfo(alias="kindVersionNum")
    """Number of the kind version whose schema the attributes match."""

    file: Optional[MemoryEntryFile] = None
    """File of the entry. Omitted when the entry holds no file."""

    producing_call_id: Optional[str] = FieldInfo(alias="producingCallID", default=None)
    """ID of the workflow call whose Write Memory function saved the entry.

    Omitted for an entry created through the API.
    """
