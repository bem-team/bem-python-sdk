# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .function_version_identifier_param import FunctionVersionIdentifierParam

__all__ = ["EvalTriggerEvaluationParams"]


class EvalTriggerEvaluationParams(TypedDict, total=False):
    transformation_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="transformationIDs")]]
    """Transformation IDs to evaluate. Up to 100 per request."""

    evaluation_function_version: Annotated[
        FunctionVersionIdentifierParam, PropertyInfo(alias="evaluationFunctionVersion")
    ]
    """
    Optional reference to a versioned Evaluation function whose configured
    evaluation version should be used instead of `evaluationVersion`. Mutually
    exclusive with `evaluationVersion`.
    """

    evaluation_version: Annotated[str, PropertyInfo(alias="evaluationVersion")]
    """Optional evaluation version (`0.1.0-gemini` or `0.2.0`).

    When omitted the server's default evaluation version is used. Mutually exclusive
    with `evaluationFunctionVersion`.
    """
