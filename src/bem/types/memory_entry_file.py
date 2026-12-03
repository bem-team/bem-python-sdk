# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .memory_entry_file_type import MemoryEntryFileType

__all__ = ["MemoryEntryFile"]


class MemoryEntryFile(BaseModel):
    """The file of a memory entry, as responses return it."""

    input_type: MemoryEntryFileType = FieldInfo(alias="inputType")
    """Type of the file."""

    download_url: Optional[str] = FieldInfo(alias="downloadURL", default=None)
    """Short-lived link that downloads the file.

    Each response signs a new link. Omitted when bem could not sign a link; request
    the entry again to get one.
    """

    name: Optional[str] = None
    """Name of the file as it was uploaded. Omitted when the upload had no name."""
