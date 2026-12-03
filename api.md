# Functions

Types:

```python
from bem.types import (
    ClassificationListItem,
    CreateFunction,
    EnrichConfig,
    EnrichStep,
    Function,
    FunctionAudit,
    FunctionResponse,
    FunctionType,
    ListFunctionsResponse,
    MetricComparison,
    Metrics,
    MetricsComparison,
    MetricsDetails,
    ParseConfig,
    ParseExtraFunctionConfig,
    RateConfidenceInterval,
    RenderConfig,
    RenderConfigInput,
    SendDestinationType,
    SplitFunctionSemanticPageItemClass,
    UpdateFunction,
    UserActionSummary,
    WorkflowUsageInfo,
    WriteMemoryConfig,
    FunctionCompareMetricsResponse,
    FunctionEstimateReviewRequirementsResponse,
    FunctionGetMetricsResponse,
)
```

Methods:

- <code title="post /v3/functions">client.functions.<a href="./src/bem/resources/functions/functions.py">create</a>(\*\*<a href="src/bem/types/function_create_params.py">params</a>) -> <a href="./src/bem/types/function_response.py">FunctionResponse</a></code>
- <code title="get /v3/functions/{functionName}">client.functions.<a href="./src/bem/resources/functions/functions.py">retrieve</a>(function_name, \*\*<a href="src/bem/types/function_retrieve_params.py">params</a>) -> <a href="./src/bem/types/function_response.py">FunctionResponse</a></code>
- <code title="patch /v3/functions/{functionName}">client.functions.<a href="./src/bem/resources/functions/functions.py">update</a>(path_function_name, \*\*<a href="src/bem/types/function_update_params.py">params</a>) -> <a href="./src/bem/types/function_response.py">FunctionResponse</a></code>
- <code title="get /v3/functions">client.functions.<a href="./src/bem/resources/functions/functions.py">list</a>(\*\*<a href="src/bem/types/function_list_params.py">params</a>) -> <a href="./src/bem/types/function.py">SyncFunctionsPage[Function]</a></code>
- <code title="delete /v3/functions/{functionName}">client.functions.<a href="./src/bem/resources/functions/functions.py">delete</a>(function_name) -> None</code>
- <code title="post /v3/functions/compare">client.functions.<a href="./src/bem/resources/functions/functions.py">compare_metrics</a>(\*\*<a href="src/bem/types/function_compare_metrics_params.py">params</a>) -> <a href="./src/bem/types/function_compare_metrics_response.py">FunctionCompareMetricsResponse</a></code>
- <code title="post /v3/functions/review">client.functions.<a href="./src/bem/resources/functions/functions.py">estimate_review_requirements</a>(\*\*<a href="src/bem/types/function_estimate_review_requirements_params.py">params</a>) -> <a href="./src/bem/types/function_estimate_review_requirements_response.py">FunctionEstimateReviewRequirementsResponse</a></code>
- <code title="get /v3/functions/metrics">client.functions.<a href="./src/bem/resources/functions/functions.py">get_metrics</a>(\*\*<a href="src/bem/types/function_get_metrics_params.py">params</a>) -> <a href="./src/bem/types/function_get_metrics_response.py">FunctionGetMetricsResponse</a></code>

## Copy

Types:

```python
from bem.types.functions import FunctionCopyRequest
```

Methods:

- <code title="post /v3/functions/copy">client.functions.copy.<a href="./src/bem/resources/functions/copy.py">create</a>(\*\*<a href="src/bem/types/functions/copy_create_params.py">params</a>) -> <a href="./src/bem/types/function_response.py">FunctionResponse</a></code>

## Versions

Types:

```python
from bem.types.functions import (
    FunctionVersion,
    ListFunctionVersionsResponse,
    VersionRetrieveResponse,
)
```

Methods:

- <code title="get /v3/functions/{functionName}/versions/{versionNum}">client.functions.versions.<a href="./src/bem/resources/functions/versions.py">retrieve</a>(version_num, \*, function_name, \*\*<a href="src/bem/types/functions/version_retrieve_params.py">params</a>) -> <a href="./src/bem/types/functions/version_retrieve_response.py">VersionRetrieveResponse</a></code>
- <code title="get /v3/functions/{functionName}/versions">client.functions.versions.<a href="./src/bem/resources/functions/versions.py">list</a>(function_name, \*\*<a href="src/bem/types/functions/version_list_params.py">params</a>) -> <a href="./src/bem/types/functions/list_function_versions_response.py">ListFunctionVersionsResponse</a></code>

## Regression

Types:

```python
from bem.types.functions import RegressionApplyCorrectionsResponse, RegressionRunResponse
```

Methods:

- <code title="post /v3/functions/regression/corrections">client.functions.regression.<a href="./src/bem/resources/functions/regression.py">apply_corrections</a>(\*\*<a href="src/bem/types/functions/regression_apply_corrections_params.py">params</a>) -> <a href="./src/bem/types/functions/regression_apply_corrections_response.py">RegressionApplyCorrectionsResponse</a></code>
- <code title="post /v3/functions/regression">client.functions.regression.<a href="./src/bem/resources/functions/regression.py">run</a>(\*\*<a href="src/bem/types/functions/regression_run_params.py">params</a>) -> <a href="./src/bem/types/functions/regression_run_response.py">RegressionRunResponse</a></code>

# Calls

Types:

```python
from bem.types import Call, CallGetResponse, CallReadCapture, CallRetrieveTraceResponse
```

Methods:

- <code title="get /v3/calls/{callID}">client.calls.<a href="./src/bem/resources/calls.py">retrieve</a>(call_id) -> <a href="./src/bem/types/call_get_response.py">CallGetResponse</a></code>
- <code title="get /v3/calls">client.calls.<a href="./src/bem/resources/calls.py">list</a>(\*\*<a href="src/bem/types/call_list_params.py">params</a>) -> <a href="./src/bem/types/call.py">SyncCallsPage[Call]</a></code>
- <code title="get /v3/calls/{callID}/trace">client.calls.<a href="./src/bem/resources/calls.py">retrieve_trace</a>(call_id) -> <a href="./src/bem/types/call_retrieve_trace_response.py">CallRetrieveTraceResponse</a></code>

# Errors

Types:

```python
from bem.types import ErrorEvent, InboundEmailEvent, ErrorRetrieveResponse
```

Methods:

- <code title="get /v3/errors/{eventID}">client.errors.<a href="./src/bem/resources/errors.py">retrieve</a>(event_id) -> <a href="./src/bem/types/error_retrieve_response.py">ErrorRetrieveResponse</a></code>
- <code title="get /v3/errors">client.errors.<a href="./src/bem/resources/errors.py">list</a>(\*\*<a href="src/bem/types/error_list_params.py">params</a>) -> <a href="./src/bem/types/error_event.py">SyncErrorsPage[ErrorEvent]</a></code>

# Outputs

Types:

```python
from bem.types import AnyType, Event, InputType, OutputRetrieveResponse
```

Methods:

- <code title="get /v3/outputs/{eventID}">client.outputs.<a href="./src/bem/resources/outputs.py">retrieve</a>(event_id) -> <a href="./src/bem/types/output_retrieve_response.py">OutputRetrieveResponse</a></code>
- <code title="get /v3/outputs">client.outputs.<a href="./src/bem/resources/outputs.py">list</a>(\*\*<a href="src/bem/types/output_list_params.py">params</a>) -> <a href="./src/bem/types/event.py">SyncOutputsPage[Event]</a></code>

# Workflows

Types:

```python
from bem.types import (
    FunctionVersionIdentifier,
    Workflow,
    WorkflowAudit,
    WorkflowConnector,
    WorkflowConnectorError,
    WorkflowConnectorType,
    WorkflowEdge,
    WorkflowEdgeResponse,
    WorkflowNode,
    WorkflowNodeResponse,
    WorkflowRetrieveResponse,
    WorkflowUpdateResponse,
    WorkflowDeleteResponse,
    WorkflowCopyResponse,
)
```

Methods:

- <code title="post /v3/workflows">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">create</a>(\*\*<a href="src/bem/types/workflow_create_params.py">params</a>) -> <a href="./src/bem/types/workflow.py">Optional[Workflow]</a></code>
- <code title="get /v3/workflows/{workflowName}">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">retrieve</a>(workflow_name) -> <a href="./src/bem/types/workflow_retrieve_response.py">WorkflowRetrieveResponse</a></code>
- <code title="patch /v3/workflows/{workflowName}">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">update</a>(workflow_name, \*\*<a href="src/bem/types/workflow_update_params.py">params</a>) -> <a href="./src/bem/types/workflow_update_response.py">WorkflowUpdateResponse</a></code>
- <code title="get /v3/workflows">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">list</a>(\*\*<a href="src/bem/types/workflow_list_params.py">params</a>) -> <a href="./src/bem/types/workflow.py">SyncWorkflowsPage[Workflow]</a></code>
- <code title="delete /v3/workflows/{workflowName}">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">delete</a>(workflow_name) -> <a href="./src/bem/types/workflow_delete_response.py">WorkflowDeleteResponse</a></code>
- <code title="post /v3/workflows/{workflowName}/call">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">call</a>(workflow_name, \*\*<a href="src/bem/types/workflow_call_params.py">params</a>) -> <a href="./src/bem/types/call_get_response.py">CallGetResponse</a></code>
- <code title="post /v3/workflows/copy">client.workflows.<a href="./src/bem/resources/workflows/workflows.py">copy</a>(\*\*<a href="src/bem/types/workflow_copy_params.py">params</a>) -> <a href="./src/bem/types/workflow_copy_response.py">WorkflowCopyResponse</a></code>

## Versions

Types:

```python
from bem.types.workflows import VersionRetrieveResponse
```

Methods:

- <code title="get /v3/workflows/{workflowName}/versions/{versionNum}">client.workflows.versions.<a href="./src/bem/resources/workflows/versions.py">retrieve</a>(version_num, \*, workflow_name) -> <a href="./src/bem/types/workflows/version_retrieve_response.py">VersionRetrieveResponse</a></code>
- <code title="get /v3/workflows/{workflowName}/versions">client.workflows.versions.<a href="./src/bem/resources/workflows/versions.py">list</a>(workflow_name, \*\*<a href="src/bem/types/workflows/version_list_params.py">params</a>) -> <a href="./src/bem/types/workflow.py">SyncWorkflowVersionsPage[Workflow]</a></code>

# InferSchema

Types:

```python
from bem.types import InferSchemaCreateResponse
```

Methods:

- <code title="post /v3/infer-schema">client.infer_schema.<a href="./src/bem/resources/infer_schema.py">create</a>(\*\*<a href="src/bem/types/infer_schema_create_params.py">params</a>) -> <a href="./src/bem/types/infer_schema_create_response.py">InferSchemaCreateResponse</a></code>

# Collections

Types:

```python
from bem.types import (
    Collection,
    CollectionItem,
    CollectionListResponse,
    CollectionCountTokensResponse,
)
```

Methods:

- <code title="post /v3/collections">client.collections.<a href="./src/bem/resources/collections/collections.py">create</a>(\*\*<a href="src/bem/types/collection_create_params.py">params</a>) -> <a href="./src/bem/types/collection.py">Collection</a></code>
- <code title="get /v3/collections">client.collections.<a href="./src/bem/resources/collections/collections.py">list</a>(\*\*<a href="src/bem/types/collection_list_params.py">params</a>) -> <a href="./src/bem/types/collection_list_response.py">SyncCollectionsPage[CollectionListResponse]</a></code>
- <code title="delete /v3/collections">client.collections.<a href="./src/bem/resources/collections/collections.py">delete</a>(\*\*<a href="src/bem/types/collection_delete_params.py">params</a>) -> None</code>
- <code title="post /v3/collections/token-count">client.collections.<a href="./src/bem/resources/collections/collections.py">count_tokens</a>(\*\*<a href="src/bem/types/collection_count_tokens_params.py">params</a>) -> <a href="./src/bem/types/collection_count_tokens_response.py">CollectionCountTokensResponse</a></code>

## Items

Types:

```python
from bem.types.collections import ItemUpdateResponse, ItemAddResponse
```

Methods:

- <code title="get /v3/collections/items">client.collections.items.<a href="./src/bem/resources/collections/items.py">retrieve</a>(\*\*<a href="src/bem/types/collections/item_retrieve_params.py">params</a>) -> <a href="./src/bem/types/collection.py">Collection</a></code>
- <code title="put /v3/collections/items">client.collections.items.<a href="./src/bem/resources/collections/items.py">update</a>(\*\*<a href="src/bem/types/collections/item_update_params.py">params</a>) -> <a href="./src/bem/types/collections/item_update_response.py">ItemUpdateResponse</a></code>
- <code title="delete /v3/collections/items">client.collections.items.<a href="./src/bem/resources/collections/items.py">delete</a>(\*\*<a href="src/bem/types/collections/item_delete_params.py">params</a>) -> None</code>
- <code title="post /v3/collections/items">client.collections.items.<a href="./src/bem/resources/collections/items.py">add</a>(\*\*<a href="src/bem/types/collections/item_add_params.py">params</a>) -> <a href="./src/bem/types/collections/item_add_response.py">ItemAddResponse</a></code>

# Events

Types:

```python
from bem.types import EventSubmitFeedbackResponse
```

Methods:

- <code title="post /v3/events/{eventID}/feedback">client.events.<a href="./src/bem/resources/events.py">submit_feedback</a>(event_id, \*\*<a href="src/bem/types/event_submit_feedback_params.py">params</a>) -> <a href="./src/bem/types/event_submit_feedback_response.py">EventSubmitFeedbackResponse</a></code>

# Webhooks

Types:

```python
from bem.types import (
    ExtractWebhookEvent,
    ClassifyWebhookEvent,
    ParseWebhookEvent,
    SplitCollectionWebhookEvent,
    SplitItemWebhookEvent,
    JoinWebhookEvent,
    EnrichWebhookEvent,
    PayloadShapingWebhookEvent,
    SendWebhookEvent,
    WriteMemoryWebhookEvent,
    EvaluationWebhookEvent,
    CollectionProcessingWebhookEvent,
    UnwrapWebhookEvent,
)
```

# WebhookSecret

Types:

```python
from bem.types import WebhookSecret
```

Methods:

- <code title="post /v3/webhook-secret">client.webhook_secret.<a href="./src/bem/resources/webhook_secret.py">create</a>() -> <a href="./src/bem/types/webhook_secret.py">WebhookSecret</a></code>
- <code title="get /v3/webhook-secret">client.webhook_secret.<a href="./src/bem/resources/webhook_secret.py">retrieve</a>() -> <a href="./src/bem/types/webhook_secret.py">WebhookSecret</a></code>
- <code title="delete /v3/webhook-secret">client.webhook_secret.<a href="./src/bem/resources/webhook_secret.py">revoke</a>() -> None</code>

# Eval

Types:

```python
from bem.types import EvalTriggerEvaluationResponse
```

Methods:

- <code title="post /v3/eval">client.eval.<a href="./src/bem/resources/eval/eval.py">trigger_evaluation</a>(\*\*<a href="src/bem/types/eval_trigger_evaluation_params.py">params</a>) -> <a href="./src/bem/types/eval_trigger_evaluation_response.py">EvalTriggerEvaluationResponse</a></code>

## Results

Types:

```python
from bem.types.eval import EvaluationResults
```

Methods:

- <code title="get /v3/eval/results">client.eval.results.<a href="./src/bem/resources/eval/results.py">retrieve_results</a>(\*\*<a href="src/bem/types/eval/result_retrieve_results_params.py">params</a>) -> <a href="./src/bem/types/eval/evaluation_results.py">EvaluationResults</a></code>

## Score

Types:

```python
from bem.types.eval import EvalScoreRun, EvalScoreRunStatus, FileInput, ScoreCreateResponse
```

Methods:

- <code title="post /v3/eval/score">client.eval.score.<a href="./src/bem/resources/eval/score.py">create</a>(\*\*<a href="src/bem/types/eval/score_create_params.py">params</a>) -> <a href="./src/bem/types/eval/score_create_response.py">ScoreCreateResponse</a></code>
- <code title="get /v3/eval/score/{scoreRunID}">client.eval.score.<a href="./src/bem/resources/eval/score.py">retrieve</a>(score_run_id) -> <a href="./src/bem/types/eval/eval_score_run.py">EvalScoreRun</a></code>
- <code title="post /v3/eval/score/{scoreRunID}/cancel">client.eval.score.<a href="./src/bem/resources/eval/score.py">cancel</a>(score_run_id) -> <a href="./src/bem/types/eval/eval_score_run.py">EvalScoreRun</a></code>

# Fs

Types:

```python
from bem.types import FsOp, FNavigateResponse
```

Methods:

- <code title="post /v3/fs">client.fs.<a href="./src/bem/resources/fs.py">navigate</a>(\*\*<a href="src/bem/types/f_navigate_params.py">params</a>) -> <a href="./src/bem/types/f_navigate_response.py">FNavigateResponse</a></code>

# Connectors

Types:

```python
from bem.types import Connector, ConnectorType, ConnectorListResponse, ConnectorDeleteResponse
```

Methods:

- <code title="post /v3/connectors">client.connectors.<a href="./src/bem/resources/connectors.py">create</a>(\*\*<a href="src/bem/types/connector_create_params.py">params</a>) -> <a href="./src/bem/types/connector.py">Connector</a></code>
- <code title="get /v3/connectors">client.connectors.<a href="./src/bem/resources/connectors.py">list</a>(\*\*<a href="src/bem/types/connector_list_params.py">params</a>) -> <a href="./src/bem/types/connector_list_response.py">ConnectorListResponse</a></code>
- <code title="delete /v3/connectors/{connectorID}">client.connectors.<a href="./src/bem/resources/connectors.py">delete</a>(connector_id) -> str</code>

# Subscriptions

Types:

```python
from bem.types import SubscriptionV3, SubscriptionListResponse
```

Methods:

- <code title="post /v3/subscriptions">client.subscriptions.<a href="./src/bem/resources/subscriptions.py">create</a>(\*\*<a href="src/bem/types/subscription_create_params.py">params</a>) -> <a href="./src/bem/types/subscription_v3.py">SubscriptionV3</a></code>
- <code title="get /v3/subscriptions/{subscriptionID}">client.subscriptions.<a href="./src/bem/resources/subscriptions.py">retrieve</a>(subscription_id) -> <a href="./src/bem/types/subscription_v3.py">SubscriptionV3</a></code>
- <code title="patch /v3/subscriptions/{subscriptionID}">client.subscriptions.<a href="./src/bem/resources/subscriptions.py">update</a>(subscription_id, \*\*<a href="src/bem/types/subscription_update_params.py">params</a>) -> <a href="./src/bem/types/subscription_v3.py">SubscriptionV3</a></code>
- <code title="get /v3/subscriptions">client.subscriptions.<a href="./src/bem/resources/subscriptions.py">list</a>(\*\*<a href="src/bem/types/subscription_list_params.py">params</a>) -> <a href="./src/bem/types/subscription_list_response.py">SubscriptionListResponse</a></code>
- <code title="delete /v3/subscriptions/{subscriptionID}">client.subscriptions.<a href="./src/bem/resources/subscriptions.py">delete</a>(subscription_id) -> None</code>

# Views

Types:

```python
from bem.types import (
    FunctionIdentifier,
    TimeWindow,
    View,
    ViewAggregation,
    ViewColumn,
    ViewCreate,
    ViewFilter,
    ViewGenerateAggregationDataResponse,
    ViewGenerateTableDataResponse,
)
```

Methods:

- <code title="post /v3/views">client.views.<a href="./src/bem/resources/views.py">create</a>(\*\*<a href="src/bem/types/view_create_params.py">params</a>) -> <a href="./src/bem/types/view.py">View</a></code>
- <code title="get /v3/views/{view_id}">client.views.<a href="./src/bem/resources/views.py">retrieve</a>(view_id) -> <a href="./src/bem/types/view.py">View</a></code>
- <code title="put /v3/views/{view_id}">client.views.<a href="./src/bem/resources/views.py">update</a>(view_id, \*\*<a href="src/bem/types/view_update_params.py">params</a>) -> <a href="./src/bem/types/view.py">View</a></code>
- <code title="get /v3/views">client.views.<a href="./src/bem/resources/views.py">list</a>(\*\*<a href="src/bem/types/view_list_params.py">params</a>) -> <a href="./src/bem/types/view.py">SyncViewsPage[View]</a></code>
- <code title="delete /v3/views/{view_id}">client.views.<a href="./src/bem/resources/views.py">delete</a>(view_id) -> None</code>
- <code title="post /v3/views/aggregation-data">client.views.<a href="./src/bem/resources/views.py">generate_aggregation_data</a>(\*\*<a href="src/bem/types/view_generate_aggregation_data_params.py">params</a>) -> <a href="./src/bem/types/view_generate_aggregation_data_response.py">ViewGenerateAggregationDataResponse</a></code>
- <code title="post /v3/views/table-data">client.views.<a href="./src/bem/resources/views.py">generate_table_data</a>(\*\*<a href="src/bem/types/view_generate_table_data_params.py">params</a>) -> <a href="./src/bem/types/view_generate_table_data_response.py">ViewGenerateTableDataResponse</a></code>

# Buckets

Types:

```python
from bem.types import BucketV3
```

Methods:

- <code title="post /v3/buckets">client.buckets.<a href="./src/bem/resources/buckets.py">create</a>(\*\*<a href="src/bem/types/bucket_create_params.py">params</a>) -> <a href="./src/bem/types/bucket_v3.py">BucketV3</a></code>
- <code title="get /v3/buckets/{bucketID}">client.buckets.<a href="./src/bem/resources/buckets.py">retrieve</a>(bucket_id) -> <a href="./src/bem/types/bucket_v3.py">BucketV3</a></code>
- <code title="patch /v3/buckets/{bucketID}">client.buckets.<a href="./src/bem/resources/buckets.py">update</a>(bucket_id, \*\*<a href="src/bem/types/bucket_update_params.py">params</a>) -> <a href="./src/bem/types/bucket_v3.py">BucketV3</a></code>
- <code title="get /v3/buckets">client.buckets.<a href="./src/bem/resources/buckets.py">list</a>(\*\*<a href="src/bem/types/bucket_list_params.py">params</a>) -> <a href="./src/bem/types/bucket_v3.py">SyncBucketsPage[BucketV3]</a></code>
- <code title="delete /v3/buckets/{bucketID}">client.buckets.<a href="./src/bem/resources/buckets.py">delete</a>(bucket_id, \*\*<a href="src/bem/types/bucket_delete_params.py">params</a>) -> None</code>

# Entities

Types:

```python
from bem.types import (
    RelatedEntity,
    SeedRowResult,
    EntityUpdateResponse,
    EntityBulkCreateResponse,
    EntityBulkValidateResponse,
    EntityRetrieveRelationsResponse,
    EntityRetrieveSeedStatusResponse,
)
```

Methods:

- <code title="patch /v3/entities/{id}">client.entities.<a href="./src/bem/resources/entities/entities.py">update</a>(id, \*\*<a href="src/bem/types/entity_update_params.py">params</a>) -> <a href="./src/bem/types/entity_update_response.py">EntityUpdateResponse</a></code>
- <code title="post /v3/entities/bulk">client.entities.<a href="./src/bem/resources/entities/entities.py">bulk_create</a>(\*\*<a href="src/bem/types/entity_bulk_create_params.py">params</a>) -> <a href="./src/bem/types/entity_bulk_create_response.py">EntityBulkCreateResponse</a></code>
- <code title="post /v3/entities/bulk-validate">client.entities.<a href="./src/bem/resources/entities/entities.py">bulk_validate</a>(\*\*<a href="src/bem/types/entity_bulk_validate_params.py">params</a>) -> <a href="./src/bem/types/entity_bulk_validate_response.py">EntityBulkValidateResponse</a></code>
- <code title="get /v3/entities/{id}/relations">client.entities.<a href="./src/bem/resources/entities/entities.py">retrieve_relations</a>(id, \*\*<a href="src/bem/types/entity_retrieve_relations_params.py">params</a>) -> <a href="./src/bem/types/entity_retrieve_relations_response.py">EntityRetrieveRelationsResponse</a></code>
- <code title="get /v3/entities/seed/{id}">client.entities.<a href="./src/bem/resources/entities/entities.py">retrieve_seed_status</a>(id) -> <a href="./src/bem/types/entity_retrieve_seed_status_response.py">EntityRetrieveSeedStatusResponse</a></code>

## Synonyms

Types:

```python
from bem.types.entities import SynonymAddResponse
```

Methods:

- <code title="post /v3/entities/{id}/synonyms">client.entities.synonyms.<a href="./src/bem/resources/entities/synonyms.py">add</a>(id, \*\*<a href="src/bem/types/entities/synonym_add_params.py">params</a>) -> <a href="./src/bem/types/entities/synonym_add_response.py">SynonymAddResponse</a></code>
- <code title="delete /v3/entities/{id}/synonyms/{synonymID}">client.entities.synonyms.<a href="./src/bem/resources/entities/synonyms.py">remove</a>(synonym_id, \*, id, \*\*<a href="src/bem/types/entities/synonym_remove_params.py">params</a>) -> None</code>

# EntityTypes

Types:

```python
from bem.types import EntityType
```

Methods:

- <code title="post /v3/entity-types">client.entity_types.<a href="./src/bem/resources/entity_types.py">create</a>(\*\*<a href="src/bem/types/entity_type_create_params.py">params</a>) -> <a href="./src/bem/types/entity_type.py">EntityType</a></code>
- <code title="get /v3/entity-types/{typeID}">client.entity_types.<a href="./src/bem/resources/entity_types.py">retrieve</a>(type_id) -> <a href="./src/bem/types/entity_type.py">EntityType</a></code>
- <code title="patch /v3/entity-types/{typeID}">client.entity_types.<a href="./src/bem/resources/entity_types.py">update</a>(type_id, \*\*<a href="src/bem/types/entity_type_update_params.py">params</a>) -> <a href="./src/bem/types/entity_type.py">EntityType</a></code>
- <code title="delete /v3/entity-types/{typeID}">client.entity_types.<a href="./src/bem/resources/entity_types.py">delete</a>(type_id) -> None</code>

# KnowledgeGraph

Types:

```python
from bem.types import KnowledgeGraphRetrieveResponse
```

Methods:

- <code title="get /v3/knowledge-graph">client.knowledge_graph.<a href="./src/bem/resources/knowledge_graph.py">retrieve</a>(\*\*<a href="src/bem/types/knowledge_graph_retrieve_params.py">params</a>) -> <a href="./src/bem/types/knowledge_graph_retrieve_response.py">KnowledgeGraphRetrieveResponse</a></code>

# StructuredMemory

Types:

```python
from bem.types import MemoryEntryFile, MemoryEntryFileType, MemoryEntrySnapshot
```

## Buckets

Types:

```python
from bem.types.structured_memory import MemoryBucket
```

Methods:

- <code title="post /v3/structured-memory/buckets">client.structured_memory.buckets.<a href="./src/bem/resources/structured_memory/buckets.py">create</a>(\*\*<a href="src/bem/types/structured_memory/bucket_create_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_bucket.py">MemoryBucket</a></code>
- <code title="get /v3/structured-memory/buckets/{bucketKey}">client.structured_memory.buckets.<a href="./src/bem/resources/structured_memory/buckets.py">retrieve</a>(bucket_key) -> <a href="./src/bem/types/structured_memory/memory_bucket.py">MemoryBucket</a></code>
- <code title="get /v3/structured-memory/buckets">client.structured_memory.buckets.<a href="./src/bem/resources/structured_memory/buckets.py">list</a>(\*\*<a href="src/bem/types/structured_memory/bucket_list_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_bucket.py">SyncMemoryBucketsPage[MemoryBucket]</a></code>
- <code title="delete /v3/structured-memory/buckets/{bucketKey}">client.structured_memory.buckets.<a href="./src/bem/resources/structured_memory/buckets.py">delete</a>(bucket_key) -> None</code>

## Kinds

Types:

```python
from bem.types.structured_memory import MemoryKind, MemoryKindFileRule
```

Methods:

- <code title="post /v3/structured-memory/kinds">client.structured_memory.kinds.<a href="./src/bem/resources/structured_memory/kinds/kinds.py">create</a>(\*\*<a href="src/bem/types/structured_memory/kind_create_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_kind.py">MemoryKind</a></code>
- <code title="get /v3/structured-memory/kinds">client.structured_memory.kinds.<a href="./src/bem/resources/structured_memory/kinds/kinds.py">list</a>(\*\*<a href="src/bem/types/structured_memory/kind_list_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_kind.py">SyncMemoryKindsPage[MemoryKind]</a></code>

### Versions

Types:

```python
from bem.types.structured_memory.kinds import MemoryKindVersion
```

Methods:

- <code title="post /v3/structured-memory/kinds/{kindName}/versions">client.structured_memory.kinds.versions.<a href="./src/bem/resources/structured_memory/kinds/versions.py">create</a>(kind_name, \*\*<a href="src/bem/types/structured_memory/kinds/version_create_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/kinds/memory_kind_version.py">MemoryKindVersion</a></code>
- <code title="get /v3/structured-memory/kinds/{kindName}/versions/{versionNum}">client.structured_memory.kinds.versions.<a href="./src/bem/resources/structured_memory/kinds/versions.py">retrieve</a>(version_num, \*, kind_name) -> <a href="./src/bem/types/structured_memory/kinds/memory_kind_version.py">MemoryKindVersion</a></code>

## Entries

Types:

```python
from bem.types.structured_memory import MemoryEntry
```

Methods:

- <code title="post /v3/structured-memory/buckets/{bucketKey}/entries">client.structured_memory.entries.<a href="./src/bem/resources/structured_memory/entries.py">create</a>(bucket_key, \*\*<a href="src/bem/types/structured_memory/entry_create_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_entry.py">MemoryEntry</a></code>
- <code title="get /v3/structured-memory/buckets/{bucketKey}/kinds/{kindName}/entries/{entryKey}">client.structured_memory.entries.<a href="./src/bem/resources/structured_memory/entries.py">retrieve</a>(entry_key, \*, bucket_key, kind_name) -> <a href="./src/bem/types/structured_memory/memory_entry.py">MemoryEntry</a></code>
- <code title="get /v3/structured-memory/buckets/{bucketKey}/kinds/{kindName}/entries">client.structured_memory.entries.<a href="./src/bem/resources/structured_memory/entries.py">list</a>(kind_name, \*, bucket_key, \*\*<a href="src/bem/types/structured_memory/entry_list_params.py">params</a>) -> <a href="./src/bem/types/structured_memory/memory_entry.py">SyncMemoryEntriesPage[MemoryEntry]</a></code>
- <code title="delete /v3/structured-memory/buckets/{bucketKey}/kinds/{kindName}/entries/{entryKey}">client.structured_memory.entries.<a href="./src/bem/resources/structured_memory/entries.py">delete</a>(entry_key, \*, bucket_key, kind_name) -> None</code>
