# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..memory_entry_file_type import MemoryEntryFileType

__all__ = ["EntryCreateParams", "File"]


class EntryCreateParams(TypedDict, total=False):
    attributes: Required[object]
    """Attributes of the entry.

    They must match the kind version's `attributesSchema`, or the request returns
    `400` with `MEMORY_ATTRIBUTES_INVALID`.
    """

    key: Required[str]
    """
    Key of the entry: 1 to 256 letters, digits, underscores, hyphens, or periods,
    other than `.` and `..`. A live entry of the same kind with the same key in the
    bucket returns `409` with `MEMORY_IDENTITY_OCCUPIED`.
    """

    kind_name: Required[Annotated[str, PropertyInfo(alias="kindName")]]
    """Name of the entry's kind.

    An unknown kind returns `400` with `MEMORY_KIND_NOT_FOUND`.
    """

    kind_version_num: Required[Annotated[int, PropertyInfo(alias="kindVersionNum")]]
    """Number of the kind version the attributes must match.

    An unknown version returns `400` with `MEMORY_KIND_VERSION_NOT_FOUND`.
    """

    file: File
    """File of the entry.

    Required when the kind version has a file rule, and refused when it has none;
    either mistake returns `400` with `MEMORY_FILE_INVALID`.
    """


class File(TypedDict, total=False):
    """File of the entry.

    Required when the kind version has a file rule, and
    refused when it has none; either mistake returns `400` with
    `MEMORY_FILE_INVALID`.
    """

    input_content: Required[Annotated[str, PropertyInfo(alias="inputContent")]]
    """Base64-encoded file content, at most 50 MB once decoded.

    The bytes must be a file of `inputType`. In the Bem CLI, use `@path/to/file` to
    embed the file automatically.
    """

    input_type: Required[Annotated[MemoryEntryFileType, PropertyInfo(alias="inputType")]]
    """Type of the file.

    The kind version's file rule must accept it. `jfif` and `jpg` are accepted as
    `jpeg`.
    """

    name: str
    """Name of the file, used when the file is downloaded.

    At most 255 bytes, with no control characters.
    """
