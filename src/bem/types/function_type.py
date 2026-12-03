# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["FunctionType"]

FunctionType: TypeAlias = Literal[
    "transform",
    "extract",
    "route",
    "classify",
    "send",
    "split",
    "join",
    "analyze",
    "payload_shaping",
    "enrich",
    "parse",
    "render",
    "read_memory",
    "write_memory",
]
