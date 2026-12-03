# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .memory_entry_file import MemoryEntryFile

__all__ = ["MemoryEntrySnapshot"]


class MemoryEntrySnapshot(BaseModel):
    """A memory entry as it was when it was read or saved.

    A Read Capture and a
    `write_memory` event carry entries in this shape.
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
