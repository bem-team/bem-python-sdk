# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["WriteMemoryConfig"]


class WriteMemoryConfig(BaseModel):
    """The kind and kind version that a Write Memory function saves entries
    under.

    The kind version must have no file rule, because a Write Memory
    function saves no file; a kind version with a file rule returns `400` with
    `MEMORY_KIND_REQUIRES_FILE`.
    """

    kind_name: str = FieldInfo(alias="kindName")
    """Name of the kind. An unknown kind returns `400` with `MEMORY_KIND_NOT_FOUND`."""

    kind_version_num: int = FieldInfo(alias="kindVersionNum")
    """Number of the kind version, 1 or greater.

    An unknown version returns `400` with `MEMORY_KIND_VERSION_NOT_FOUND`.
    """
