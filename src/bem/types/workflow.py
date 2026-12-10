# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .workflow_audit import WorkflowAudit
from .workflow_edge_response import WorkflowEdgeResponse
from .workflow_node_response import WorkflowNodeResponse
from .workflow_connector_type import WorkflowConnectorType

__all__ = ["Workflow", "Connector", "ConnectorParagon"]


class ConnectorParagon(BaseModel):
    """Paragon-integration configuration on a workflow connector."""

    configuration: object
    """Opaque per-integration configuration (e.g. `{"folderId": "..."}`)."""

    integration: str
    """Paragon integration key (e.g. "googledrive")."""

    sync_id: str = FieldInfo(alias="syncID")
    """Paragon sync ID managed by the server. Read-only."""


class Connector(BaseModel):
    """A connector attached to a workflow. Ingestion point that triggers the workflow."""

    connector_id: str = FieldInfo(alias="connectorID")
    """Unique connector API ID."""

    name: str
    """Human-friendly connector name."""

    type: WorkflowConnectorType
    """Discriminator for a workflow connector. V3 supports `paragon` only."""

    paragon: Optional[ConnectorParagon] = None
    """Paragon-integration configuration on a workflow connector."""


class Workflow(BaseModel):
    """V3 read representation of a workflow version."""

    id: str
    """Unique identifier of the workflow."""

    connectors: List[Connector]
    """Connectors currently attached to this workflow.

    For version-scoped reads (`/versions/{n}`) this is always empty — connectors are
    current-state and not part of version history.
    """

    created_at: datetime = FieldInfo(alias="createdAt")
    """The date and time the workflow was created."""

    edges: List[WorkflowEdgeResponse]
    """All directed edges in this workflow version's DAG."""

    main_node_name: str = FieldInfo(alias="mainNodeName")
    """Name of the entry-point call-site node."""

    name: str
    """Unique name of the workflow within the environment."""

    nodes: List[WorkflowNodeResponse]
    """All call-site nodes in this workflow version's DAG."""

    restricted: bool
    """
    Whether this workflow is hidden from other members of the account in the bem web
    app. When true, only account owners and admins and explicitly granted users see
    the workflow and its calls, outputs, and errors in the app. On the API, an API
    key with the `admin` role still reads a restricted workflow and its data. For a
    key with any other role, lists of workflows, calls, outputs and errors leave it
    out, and requests for it by ID return `404`.
    """

    updated_at: datetime = FieldInfo(alias="updatedAt")
    """The date and time the workflow was last updated."""

    version_num: int = FieldInfo(alias="versionNum")
    """Version number of this workflow version."""

    audit: Optional[WorkflowAudit] = None
    """Audit trail information."""

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)
    """Human-readable display name."""

    email_address: Optional[str] = FieldInfo(alias="emailAddress", default=None)
    """Inbound email address associated with the workflow, if any."""

    tags: Optional[List[str]] = None
    """Tags associated with the workflow."""
