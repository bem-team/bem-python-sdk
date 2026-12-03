# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..memory_entry_file_type import MemoryEntryFileType

__all__ = ["MemoryKindFileRuleParam"]


class MemoryKindFileRuleParam(TypedDict, total=False):
    """The file rule of a kind version.

    When a version has a file rule, every entry
    of that version holds exactly one file, of a type that `inputTypes` lists.
    A rule with no `inputTypes`, an empty `inputTypes`, or any other member
    returns `400` with `MEMORY_REQUEST_INVALID`.
    """

    input_types: Required[Annotated[List[MemoryEntryFileType], PropertyInfo(alias="inputTypes")]]
    """Entry file types that this version accepts: one or more.

    `jfif` and `jpg` are accepted as `jpeg`.
    """
