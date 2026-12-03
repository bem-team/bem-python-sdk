# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from .memory_kind_file_rule_param import MemoryKindFileRuleParam

__all__ = ["KindCreateParams"]


class KindCreateParams(TypedDict, total=False):
    attributes_schema: Required[Annotated[object, PropertyInfo(alias="attributesSchema")]]
    """
    JSON Schema that the `attributes` of every entry of version 1 must match. The
    root must be an object, and the schema follows the same rules as an Extract
    function's `outputSchema`. A schema that breaks these rules returns `400` with
    `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.

    Responses return the schema's object keys in storage order, which can differ
    from the order you sent.
    """

    name: Required[str]
    """Name of the kind: 1 to 128 letters, digits, underscores, or hyphens.

    A kind with the same name returns `409` with `MEMORY_KIND_NAME_TAKEN`.
    """

    file: MemoryKindFileRuleParam
    """File rule of version 1.

    Omit it when entries of this version hold no file. Set it, with the accepted
    types in `inputTypes`, when every entry of this version must hold one file.
    """
