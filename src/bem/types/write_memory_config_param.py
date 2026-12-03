# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["WriteMemoryConfigParam"]


class WriteMemoryConfigParam(TypedDict, total=False):
    """The kind and kind version that a Write Memory function saves entries
    under.

    The kind version must have no file rule, because a Write Memory
    function saves no file; a kind version with a file rule returns `400` with
    `MEMORY_KIND_REQUIRES_FILE`.
    """

    kind_name: Required[Annotated[str, PropertyInfo(alias="kindName")]]
    """Name of the kind. An unknown kind returns `400` with `MEMORY_KIND_NOT_FOUND`."""

    kind_version_num: Required[Annotated[int, PropertyInfo(alias="kindVersionNum")]]
    """Number of the kind version, 1 or greater.

    An unknown version returns `400` with `MEMORY_KIND_VERSION_NOT_FOUND`.
    """
