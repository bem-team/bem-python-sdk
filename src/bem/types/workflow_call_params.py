# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .input_type import InputType
from .eval.file_input_param import FileInputParam

__all__ = ["WorkflowCallParams", "Input", "InputBatchFiles", "InputBatchFilesInput", "Memory"]


class WorkflowCallParams(TypedDict, total=False):
    input: Required[Input]
    """Input file(s) for a call. Provide exactly one of `singleFile` or `batchFiles`.

    In the CLI, use the nested flags `--input.single-file` or `--input.batch-files`
    with `@path/to/file` for automatic file embedding:
    `--input.single-file '{"inputContent": "@invoice.pdf", "inputType": "pdf"}' --wait`
    """

    wait: bool
    """
    Block until the call completes (up to 30 seconds) and return the finished call
    object. Default: `false`. This is a boolean flag — use `--wait` or
    `--wait=true`, not `--wait true`.
    """

    bucket: str
    """
    Optional bucket NAME that entities extracted by the workflow's parse function(s)
    land in. Resolution precedence: this call-level bucket > the parse function's
    configured `defaultBucket` > the account+environment default bucket. A
    non-existent bucket name returns 400, but only when the workflow contains a
    parse function; on a parse-free workflow it is ignored.
    """

    call_reference_id: Annotated[str, PropertyInfo(alias="callReferenceID")]
    """Your reference ID for tracking this call."""

    memory: Memory
    """
    Structured Memory input: the selectors the workflow's Read Memory node reads
    (`read`) and the entry its Write Memory node saves (`write`). Required when the
    workflow has either node, and refused when it has neither.
    """

    metadata: object
    """Arbitrary JSON object attached to this call.

    Stored on the call record and injected into `transformedContent` under the
    reserved `_metadata` key (alongside `referenceID`). Must be a JSON object.
    Maximum size: 4 KB.
    """


class InputBatchFilesInput(TypedDict, total=False):
    input_content: Required[Annotated[str, PropertyInfo(alias="inputContent")]]
    """Base64-encoded file content.

    In the Bem CLI, use `@path/to/file` to embed file contents automatically.
    """

    input_type: Required[Annotated[InputType, PropertyInfo(alias="inputType")]]
    """The input type of the content you're sending for transformation.

    `jfif` is accepted as an alias for `jpeg` — JFIF is the same format under a
    different extension — and is normalized to `jpeg`, so responses and webhooks
    report `jpeg` for a JFIF upload. The undeclared alias `jpg` behaves the same
    way.
    """

    item_reference_id: Annotated[str, PropertyInfo(alias="itemReferenceID")]

    tag: str
    """Caller-supplied label for this document (e.g.

    "invoice", "purchase_order"), shown to the model to help it tell inputs apart.
    Currently used by Join functions.
    """


class InputBatchFiles(TypedDict, total=False):
    """Multiple files to process in one call.

    Each item in the `inputs` array has its own `inputContent` and `inputType`.
    """

    inputs: Iterable[InputBatchFilesInput]


class Input(TypedDict, total=False):
    """Input file(s) for a call. Provide exactly one of `singleFile` or `batchFiles`.

    In the CLI, use the nested flags `--input.single-file` or `--input.batch-files`
    with `@path/to/file` for automatic file embedding:
    `--input.single-file '{"inputContent": "@invoice.pdf", "inputType": "pdf"}' --wait`
    """

    batch_files: Annotated[InputBatchFiles, PropertyInfo(alias="batchFiles")]
    """Multiple files to process in one call.

    Each item in the `inputs` array has its own `inputContent` and `inputType`.
    """

    single_file: Annotated[FileInputParam, PropertyInfo(alias="singleFile")]
    """A single file input with base64-encoded content.

    When using the Bem CLI, use `@path/to/file` in the `inputContent` field to
    automatically read and base64-encode the file:
    `--input.single-file '{"inputContent": "@file.pdf", "inputType": "pdf"}' --wait`
    """


class Memory(TypedDict, total=False):
    """
    Structured Memory input: the selectors the workflow's Read Memory node
    reads (`read`) and the entry its Write Memory node saves (`write`).
    Required when the workflow has either node, and refused when it has
    neither.
    """

    read: SequenceNotStr[str]
    """1 to 10 selectors.

    Together they must resolve to at most 20 entries, and the files of those entries
    must total at most 100 MB, or the call returns `400` with
    `MEMORY_READ_LIMIT_EXCEEDED`. Every bucket and kind they name must exist.

    A call with a Read Memory node refuses video and `xlsx` input. When a selected
    entry holds a file, the call input must be one PDF or one image.
    """

    write: str
    """The one entry the call's Write Memory node saves.

    The bucket must exist when the call is made. The save fails if a live entry of
    the function's kind already has the key in the bucket.
    """
