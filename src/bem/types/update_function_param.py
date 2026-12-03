# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .parse_config_param import ParseConfigParam
from .enrich_config_param import EnrichConfigParam
from .send_destination_type import SendDestinationType
from .render_config_input_param import RenderConfigInputParam
from .write_memory_config_param import WriteMemoryConfigParam
from .classification_list_item_param import ClassificationListItemParam
from .parse_extra_function_config_param import ParseExtraFunctionConfigParam
from .split_function_semantic_page_item_class_param import SplitFunctionSemanticPageItemClassParam

__all__ = [
    "UpdateFunctionParam",
    "ExtractFunction",
    "ClassifyFunction",
    "SendFunction",
    "SplitFunction",
    "SplitFunctionPrintPageSplitConfig",
    "SplitFunctionSemanticPageSplitConfig",
    "JoinFunction",
    "PayloadShapingFunction",
    "UpsertEnrichFunction",
    "ParseFunction",
    "RenderFunction",
    "EvaluationFunction",
    "ReadMemoryFunction",
    "WriteMemoryFunction",
]


class ExtractFunction(TypedDict, total=False):
    type: Required[Literal["extract"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    enable_bounding_boxes: Annotated[bool, PropertyInfo(alias="enableBoundingBoxes")]
    """Whether bounding box extraction is enabled.

    Applies to vision input types (pdf, png, jpeg, heic, heif, webp) that dispatch
    through the analyze path. When true, the function returns the document regions
    (page, coordinates) from which each field was extracted. Enabling this
    automatically configures the function to use the bounding box model. Disabling
    resets to the default.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    output_schema: Annotated[object, PropertyInfo(alias="outputSchema")]
    """Desired output structure defined in standard JSON Schema convention."""

    output_schema_name: Annotated[str, PropertyInfo(alias="outputSchemaName")]
    """Name of output schema object."""

    super_extract: Annotated[bool, PropertyInfo(alias="superExtract")]
    """Whether super extract is enabled.

    When true, a PDF of five or more pages is extracted in page chunks, and each
    chunk runs with context read from the whole document. A PDF too short to split,
    an output schema with no top-level array field, any other file type, and a
    function with `enableBoundingBoxes` set all extract on the standard path
    instead.
    """

    tabular_chunking_enabled: Annotated[bool, PropertyInfo(alias="tabularChunkingEnabled")]
    """Whether tabular chunking is enabled.

    When true, tables in CSV/Excel files are processed in row batches rather than
    all at once.
    """

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class ClassifyFunction(TypedDict, total=False):
    """V3 create/update variants of the shared function payloads.

    The V3 Functions API no longer accepts the legacy `transform` or `analyze`
    function types when creating new functions or updating existing ones — both
    have been unified under `extract`. Existing functions of those types remain
    readable and callable via V3, so the V3 read-side unions still include
    `transform` and `analyze` variants.

    The V3 API also exposes `classify` in place of the legacy `route` type on
    create/update, with `classifications` in place of `routes`. Read-side
    `ClassifyFunction` / `ClassifyFunctionVersion` / `ClassificationList` are
    defined in the shared functions models and used by both the V2 and V3
    response unions (existing classify functions are returned from V2 GET
    endpoints verbatim).V3 wire form of the classify function upsert payload.
    """

    type: Required[Literal["classify"]]

    classifications: Iterable[ClassificationListItemParam]
    """List of classifications a classify function can produce.

    Shares the underlying route list shape.
    """

    description: str
    """Description of classifier.

    Can be used to provide additional context on classifier's purpose and expected
    inputs.
    """

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    native_visual_input: Annotated[bool, PropertyInfo(alias="nativeVisualInput")]
    """
    When true, image and PDF inputs are sent directly to the model for routing
    instead of being OCR'd to text first. Defaults to true for new classify
    functions and false for the legacy route type.
    """

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class SendFunction(TypedDict, total=False):
    type: Required[Literal["send"]]

    destination_type: Annotated[SendDestinationType, PropertyInfo(alias="destinationType")]
    """Destination type for a Send function."""

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    google_drive_folder_id: Annotated[str, PropertyInfo(alias="googleDriveFolderId")]
    """Google Drive folder ID.

    Required when destinationType is google_drive. Managed via Paragon OAuth.
    """

    s3_bucket: Annotated[str, PropertyInfo(alias="s3Bucket")]
    """S3 bucket to upload the payload to. Required when destinationType is s3."""

    s3_prefix: Annotated[str, PropertyInfo(alias="s3Prefix")]
    """Optional S3 key prefix (folder path)."""

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""

    webhook_signing_enabled: Annotated[bool, PropertyInfo(alias="webhookSigningEnabled")]
    """
    Whether to sign webhook deliveries with an HMAC-SHA256 `bem-signature` header.
    Defaults to `true` when omitted — signing is on by default for new send
    functions. Set explicitly to `false` to disable.
    """

    webhook_url: Annotated[str, PropertyInfo(alias="webhookUrl")]
    """Webhook URL to POST the payload to. Required when destinationType is webhook."""


class SplitFunctionPrintPageSplitConfig(TypedDict, total=False):
    next_function_id: Annotated[str, PropertyInfo(alias="nextFunctionID")]

    next_function_name: Annotated[str, PropertyInfo(alias="nextFunctionName")]


class SplitFunctionSemanticPageSplitConfig(TypedDict, total=False):
    item_classes: Annotated[Iterable[SplitFunctionSemanticPageItemClassParam], PropertyInfo(alias="itemClasses")]


class SplitFunction(TypedDict, total=False):
    type: Required[Literal["split"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    print_page_split_config: Annotated[SplitFunctionPrintPageSplitConfig, PropertyInfo(alias="printPageSplitConfig")]

    semantic_page_split_config: Annotated[
        SplitFunctionSemanticPageSplitConfig, PropertyInfo(alias="semanticPageSplitConfig")
    ]

    split_type: Annotated[Literal["print_page", "semantic_page"], PropertyInfo(alias="splitType")]

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class JoinFunction(TypedDict, total=False):
    type: Required[Literal["join"]]

    description: str
    """Description of join function."""

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    join_type: Annotated[Literal["standard"], PropertyInfo(alias="joinType")]
    """The type of join to perform."""

    output_schema: Annotated[object, PropertyInfo(alias="outputSchema")]
    """Desired output structure defined in standard JSON Schema convention."""

    output_schema_name: Annotated[str, PropertyInfo(alias="outputSchemaName")]
    """Name of output schema object."""

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class PayloadShapingFunction(TypedDict, total=False):
    """
    A function that transforms and customizes input payloads using JMESPath expressions.
    Payload shaping allows you to extract specific data, perform calculations, and reshape
    complex input structures into simplified, standardized output formats tailored to your
    downstream systems or business requirements.
    """

    type: Required[Literal["payload_shaping"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    shaping_schema: Annotated[str, PropertyInfo(alias="shapingSchema")]
    """
    JMESPath expression that defines how to transform and customize the input
    payload structure. Payload shaping allows you to extract, reshape, and
    reorganize data from complex input payloads into a simplified, standardized
    output format. Use JMESPath syntax to select specific fields, perform
    calculations, and create new data structures tailored to your needs.
    """

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class UpsertEnrichFunction(TypedDict, total=False):
    type: Required[Literal["enrich"]]

    config: EnrichConfigParam
    """Configuration for an enrich function.

    **How Enrich Functions Work:**

    Enrich functions augment JSON input with data from external sources. They take
    JSON input (typically from a previous function), extract specified fields, fetch
    or search for matching data, and inject the results back into the JSON.

    **Data Sources:**

    - **Collections** (`source: "collection"`): Vector/keyword search against a BEM
      collection. Best for semantic matching against pre-indexed documents.
    - **Endpoints** (`source: "endpoint"`): HTTP call to any user-provided REST API.
      Best for looking up live data from CRMs, ERPs, or other external systems.
      Optionally uses LLM agent reasoning to rank candidates returned by the
      endpoint.

    **Input Requirements:**

    - Must receive JSON input (typically from a previous function's output)

    **Example Use Cases:**

    - Match product descriptions to SKU codes from a product catalog collection
    - Enrich customer data with account details from a CRM endpoint
    - Use LLM agent reasoning to fuzzy-match line item descriptions to catalog
      products

    **Configuration:**

    - Define named endpoints (for endpoint-source steps)
    - Define one or more enrichment steps; steps are executed sequentially
    """


class ParseFunction(TypedDict, total=False):
    type: Required[Literal["parse"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    extra_config: Annotated[ParseExtraFunctionConfigParam, PropertyInfo(alias="extraConfig")]
    """Cross-cutting toggles for Parse functions.

    Mirrors the `extraConfig` surface on Extract / Join — separated from
    `parseConfig` so the per-call Parse output shape stays distinct from
    operator-level execution flags.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    parse_config: Annotated[ParseConfigParam, PropertyInfo(alias="parseConfig")]
    """Per-version configuration for a Parse function.

    Parse renders document pages (PDF, image) via vision LLM and emits structured
    JSON. The two toggles below independently control entity extraction (a per-call
    output concern) and cross-document memory linking (an environment-wide concern).
    """

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class RenderFunction(TypedDict, total=False):
    type: Required[Literal["render"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    render_config: Annotated[RenderConfigInputParam, PropertyInfo(alias="renderConfig")]
    """Request-side render configuration.

    Carries the template document as base64-encoded `.docx` bytes: the server
    validates them, stores the template, and derives the placeholder/style-id
    contract at create/update time, so clients never submit `placeholders` or
    `styleIds`. The response shape (`RenderConfig`) returns the derived contract.
    """

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class EvaluationFunction(TypedDict, total=False):
    """
    A function that grades another function's output against schema-defined
    ground truth signals (confidence, hallucination detection, relevance).
    """

    type: Required[Literal["evaluation"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class ReadMemoryFunction(TypedDict, total=False):
    """A function that reads Structured Memory into a workflow.

    It has no configuration.
    """

    type: Required[Literal["read_memory"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""


class WriteMemoryFunction(TypedDict, total=False):
    """A function that saves an Extract output as a Structured Memory entry."""

    type: Required[Literal["write_memory"]]

    display_name: Annotated[str, PropertyInfo(alias="displayName")]
    """Display name of function.

    Human-readable name to help you identify the function.
    """

    function_name: Annotated[str, PropertyInfo(alias="functionName")]
    """Name of function. Must be UNIQUE on a per-environment basis."""

    tags: SequenceNotStr[str]
    """Array of tags to categorize and organize functions."""

    write_memory_config: Annotated[WriteMemoryConfigParam, PropertyInfo(alias="writeMemoryConfig")]
    """The kind and kind version the function saves entries under.

    Omit it to keep the current ones.
    """


UpdateFunctionParam: TypeAlias = Union[
    ExtractFunction,
    ClassifyFunction,
    SendFunction,
    SplitFunction,
    JoinFunction,
    PayloadShapingFunction,
    UpsertEnrichFunction,
    ParseFunction,
    RenderFunction,
    EvaluationFunction,
    ReadMemoryFunction,
    WriteMemoryFunction,
]
