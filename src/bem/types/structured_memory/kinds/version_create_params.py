# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo
from ..memory_kind_file_rule_param import MemoryKindFileRuleParam

__all__ = ["VersionCreateParams"]


class VersionCreateParams(TypedDict, total=False):
    attributes_schema: Required[Annotated[object, PropertyInfo(alias="attributesSchema")]]
    """JSON Schema that the `attributes` of every entry of the new version must match.

    The root must be an object, and the schema follows the same rules as an Extract
    function's `outputSchema`. A schema that breaks these rules returns `400` with
    `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.
    """

    file: MemoryKindFileRuleParam
    """File rule of the new version.

    Omit it when entries of this version hold no file. Set it, with the accepted
    types in `inputTypes`, when every entry of this version must hold one file.
    """
