# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .memory_entry_snapshot import MemoryEntrySnapshot

__all__ = ["CallReadCapture"]


class CallReadCapture(BaseModel):
    """
    What a workflow call read from memory: its selectors and the entries they
    resolved to when bem accepted the call. Present only on calls of a workflow
    with a Read Memory node.

    The Extract that the Read Memory node feeds receives these entries as
    context. An evaluation of that Extract's output runs without the Read
    Capture.
    """

    entries: List[MemoryEntrySnapshot]
    """The entries the selectors resolved to: at most 20."""

    selectors: List[str]
    """
    The call's selectors in normalized form, for example
    `bem://memory/buckets/supplier-1042?kind=invoice`. They can differ in form from
    the strings the call sent.
    """
