# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from bem import Bem, AsyncBem
from bem.types import (
    Function,
    FunctionResponse,
    FunctionGetMetricsResponse,
    FunctionCompareMetricsResponse,
    FunctionEstimateReviewRequirementsResponse,
)
from tests.utils import assert_matches_type
from bem.pagination import SyncFunctionsPage, AsyncFunctionsPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFunctions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="extract",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="extract",
            display_name="displayName",
            enable_bounding_boxes=True,
            output_schema={},
            output_schema_name="outputSchemaName",
            super_extract=True,
            tabular_chunking_enabled=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="extract",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="extract",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="classify",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="classify",
            classifications=[
                {
                    "name": "name",
                    "description": "description",
                    "function_id": "functionID",
                    "function_name": "functionName",
                    "is_error_fallback": True,
                    "origin": {"email": {"patterns": ["string"]}},
                    "regex": {"patterns": ["string"]},
                }
            ],
            description="description",
            display_name="displayName",
            native_visual_input=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="classify",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="classify",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_3(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="send",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_3(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="send",
            destination_type="webhook",
            display_name="displayName",
            google_drive_folder_id="googleDriveFolderId",
            s3_bucket="s3Bucket",
            s3_prefix="s3Prefix",
            tags=["string"],
            webhook_signing_enabled=True,
            webhook_url="webhookUrl",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_3(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="send",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_3(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="send",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_4(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="split",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_4(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="split",
            display_name="displayName",
            print_page_split_config={
                "next_function_id": "nextFunctionID",
                "next_function_name": "nextFunctionName",
            },
            semantic_page_split_config={
                "item_classes": [
                    {
                        "name": "name",
                        "description": "description",
                        "next_function_id": "nextFunctionID",
                        "next_function_name": "nextFunctionName",
                    }
                ]
            },
            split_type="print_page",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_4(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="split",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_4(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="split",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_5(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="join",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_5(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="join",
            description="description",
            display_name="displayName",
            join_type="standard",
            output_schema={},
            output_schema_name="outputSchemaName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_5(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="join",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_5(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="join",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_6(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="payload_shaping",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_6(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="payload_shaping",
            display_name="displayName",
            shaping_schema="shapingSchema",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_6(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="payload_shaping",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_6(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="payload_shaping",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_7(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="enrich",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_7(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="enrich",
            config={
                "steps": [
                    {
                        "source_field": "sourceField",
                        "target_field": "targetField",
                        "collection_name": "collectionName",
                        "endpoint_name": "endpointName",
                        "include_score": True,
                        "include_subcollections": True,
                        "score_threshold": 0,
                        "search_mode": "semantic",
                        "source": "collection",
                        "top_k": 1,
                    }
                ],
                "endpoints": [
                    {
                        "method": "GET",
                        "name": "name",
                        "url": "url",
                        "body_template": "bodyTemplate",
                        "headers": {},
                        "match_instructions": "matchInstructions",
                        "match_top_k": 1,
                        "max_candidates": 1,
                        "max_pages": 1,
                        "next_page_param": "nextPageParam",
                        "next_page_path": "nextPagePath",
                        "query_param": "queryParam",
                        "response_path": "responsePath",
                    }
                ],
            },
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_7(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="enrich",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_7(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="enrich",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_8(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="parse",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_8(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="parse",
            display_name="displayName",
            extra_config={"enable_bounding_boxes": True},
            parse_config={
                "default_bucket": "defaultBucket",
                "extract_entities": True,
                "link_across_documents": True,
                "schema": {},
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_8(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="parse",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_8(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="parse",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_9(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_9(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            render_config={
                "template": {
                    "base64": "base64",
                    "name": "name",
                }
            },
            type="render",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_9(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_9(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_10(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="evaluation",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_10(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="evaluation",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_10(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="evaluation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_10(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="evaluation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_11(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="read_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_11(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="read_memory",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_11(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="read_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_11(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="read_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_12(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_12(self, client: Bem) -> None:
        function = client.functions.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_12(self, client: Bem) -> None:
        response = client.functions.with_raw_response.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_12(self, client: Bem) -> None:
        with client.functions.with_streaming_response.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Bem) -> None:
        function = client.functions.retrieve(
            function_name="functionName",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Bem) -> None:
        function = client.functions.retrieve(
            function_name="functionName",
            include_extra_settings=True,
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Bem) -> None:
        response = client.functions.with_raw_response.retrieve(
            function_name="functionName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Bem) -> None:
        with client.functions.with_streaming_response.retrieve(
            function_name="functionName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `function_name` but received ''"):
            client.functions.with_raw_response.retrieve(
                function_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_1(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="extract",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_1(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="extract",
            display_name="displayName",
            enable_bounding_boxes=True,
            function_name="functionName",
            output_schema={},
            output_schema_name="outputSchemaName",
            super_extract=True,
            tabular_chunking_enabled=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_1(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="extract",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_1(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="extract",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_1(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="extract",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_2(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="classify",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_2(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="classify",
            classifications=[
                {
                    "name": "name",
                    "description": "description",
                    "function_id": "functionID",
                    "function_name": "functionName",
                    "is_error_fallback": True,
                    "origin": {"email": {"patterns": ["string"]}},
                    "regex": {"patterns": ["string"]},
                }
            ],
            description="description",
            display_name="displayName",
            function_name="functionName",
            native_visual_input=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_2(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="classify",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_2(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="classify",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_2(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="classify",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_3(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="send",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_3(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="send",
            destination_type="webhook",
            display_name="displayName",
            function_name="functionName",
            google_drive_folder_id="googleDriveFolderId",
            s3_bucket="s3Bucket",
            s3_prefix="s3Prefix",
            tags=["string"],
            webhook_signing_enabled=True,
            webhook_url="webhookUrl",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_3(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="send",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_3(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="send",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_3(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="send",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_4(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="split",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_4(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="split",
            display_name="displayName",
            function_name="functionName",
            print_page_split_config={
                "next_function_id": "nextFunctionID",
                "next_function_name": "nextFunctionName",
            },
            semantic_page_split_config={
                "item_classes": [
                    {
                        "name": "name",
                        "description": "description",
                        "next_function_id": "nextFunctionID",
                        "next_function_name": "nextFunctionName",
                    }
                ]
            },
            split_type="print_page",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_4(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="split",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_4(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="split",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_4(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="split",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_5(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="join",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_5(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="join",
            description="description",
            display_name="displayName",
            function_name="functionName",
            join_type="standard",
            output_schema={},
            output_schema_name="outputSchemaName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_5(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="join",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_5(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="join",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_5(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="join",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_6(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="payload_shaping",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_6(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="payload_shaping",
            display_name="displayName",
            function_name="functionName",
            shaping_schema="shapingSchema",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_6(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="payload_shaping",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_6(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="payload_shaping",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_6(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="payload_shaping",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_7(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="enrich",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_7(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="enrich",
            config={
                "steps": [
                    {
                        "source_field": "sourceField",
                        "target_field": "targetField",
                        "collection_name": "collectionName",
                        "endpoint_name": "endpointName",
                        "include_score": True,
                        "include_subcollections": True,
                        "score_threshold": 0,
                        "search_mode": "semantic",
                        "source": "collection",
                        "top_k": 1,
                    }
                ],
                "endpoints": [
                    {
                        "method": "GET",
                        "name": "name",
                        "url": "url",
                        "body_template": "bodyTemplate",
                        "headers": {},
                        "match_instructions": "matchInstructions",
                        "match_top_k": 1,
                        "max_candidates": 1,
                        "max_pages": 1,
                        "next_page_param": "nextPageParam",
                        "next_page_path": "nextPagePath",
                        "query_param": "queryParam",
                        "response_path": "responsePath",
                    }
                ],
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_7(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="enrich",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_7(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="enrich",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_7(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="enrich",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_8(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="parse",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_8(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="parse",
            display_name="displayName",
            extra_config={"enable_bounding_boxes": True},
            function_name="functionName",
            parse_config={
                "default_bucket": "defaultBucket",
                "extract_entities": True,
                "link_across_documents": True,
                "schema": {},
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_8(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="parse",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_8(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="parse",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_8(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="parse",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_9(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="render",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_9(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="render",
            display_name="displayName",
            function_name="functionName",
            render_config={
                "template": {
                    "base64": "base64",
                    "name": "name",
                }
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_9(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="render",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_9(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="render",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_9(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="render",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_10(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="evaluation",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_10(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="evaluation",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_10(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="evaluation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_10(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="evaluation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_10(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="evaluation",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_11(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="read_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_11(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="read_memory",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_11(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="read_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_11(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="read_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_11(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="read_memory",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_overload_12(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="write_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params_overload_12(self, client: Bem) -> None:
        function = client.functions.update(
            path_function_name="functionName",
            type="write_memory",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_overload_12(self, client: Bem) -> None:
        response = client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="write_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_overload_12(self, client: Bem) -> None:
        with client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="write_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_overload_12(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            client.functions.with_raw_response.update(
                path_function_name="",
                type="write_memory",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Bem) -> None:
        function = client.functions.list()
        assert_matches_type(SyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Bem) -> None:
        function = client.functions.list(
            display_name="displayName",
            ending_before="endingBefore",
            function_ids=["string"],
            function_names=["string"],
            include_extra_settings=True,
            limit=1,
            sort_order="asc",
            starting_after="startingAfter",
            tags=["string"],
            types=["transform"],
            workflow_ids=["string"],
            workflow_id_version_nums=["string"],
            workflow_names=["string"],
            workflow_name_version_nums=["string"],
        )
        assert_matches_type(SyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Bem) -> None:
        response = client.functions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(SyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Bem) -> None:
        with client.functions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(SyncFunctionsPage[Function], function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Bem) -> None:
        function = client.functions.delete(
            "functionName",
        )
        assert function is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Bem) -> None:
        response = client.functions.with_raw_response.delete(
            "functionName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert function is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Bem) -> None:
        with client.functions.with_streaming_response.delete(
            "functionName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert function is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `function_name` but received ''"):
            client.functions.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_compare_metrics(self, client: Bem) -> None:
        function = client.functions.compare_metrics(
            function_name="invoice-extractor",
        )
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_compare_metrics_with_all_params(self, client: Bem) -> None:
        function = client.functions.compare_metrics(
            function_name="invoice-extractor",
            baseline_version_num=2,
            comparison_version_num=3,
            is_regression=True,
        )
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_compare_metrics(self, client: Bem) -> None:
        response = client.functions.with_raw_response.compare_metrics(
            function_name="invoice-extractor",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_compare_metrics(self, client: Bem) -> None:
        with client.functions.with_streaming_response.compare_metrics(
            function_name="invoice-extractor",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_estimate_review_requirements(self, client: Bem) -> None:
        function = client.functions.estimate_review_requirements(
            function_name="invoice-extractor",
        )
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_estimate_review_requirements_with_all_params(self, client: Bem) -> None:
        function = client.functions.estimate_review_requirements(
            function_name="invoice-extractor",
            confidence_levels=[0],
            confidence_method="wald",
            function_version_num=2,
            is_regression=True,
            margin_of_error=0.05,
            threshold_max=0,
            threshold_min=0,
            threshold_step=0.001,
        )
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_estimate_review_requirements(self, client: Bem) -> None:
        response = client.functions.with_raw_response.estimate_review_requirements(
            function_name="invoice-extractor",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_estimate_review_requirements(self, client: Bem) -> None:
        with client.functions.with_streaming_response.estimate_review_requirements(
            function_name="invoice-extractor",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_metrics(self, client: Bem) -> None:
        function = client.functions.get_metrics()
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_metrics_with_all_params(self, client: Bem) -> None:
        function = client.functions.get_metrics(
            display_name="displayName",
            ending_before="endingBefore",
            function_ids=["string"],
            function_names=["string"],
            limit=1,
            sort_order="asc",
            starting_after="startingAfter",
            tags=["string"],
            types=["transform"],
            workflow_ids=["string"],
            workflow_id_version_nums=["string"],
            workflow_names=["string"],
            workflow_name_version_nums=["string"],
        )
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_metrics(self, client: Bem) -> None:
        response = client.functions.with_raw_response.get_metrics()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = response.parse()
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_metrics(self, client: Bem) -> None:
        with client.functions.with_streaming_response.get_metrics() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = response.parse()
            assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncFunctions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="extract",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="extract",
            display_name="displayName",
            enable_bounding_boxes=True,
            output_schema={},
            output_schema_name="outputSchemaName",
            super_extract=True,
            tabular_chunking_enabled=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="extract",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="extract",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="classify",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="classify",
            classifications=[
                {
                    "name": "name",
                    "description": "description",
                    "function_id": "functionID",
                    "function_name": "functionName",
                    "is_error_fallback": True,
                    "origin": {"email": {"patterns": ["string"]}},
                    "regex": {"patterns": ["string"]},
                }
            ],
            description="description",
            display_name="displayName",
            native_visual_input=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="classify",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="classify",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_3(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="send",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_3(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="send",
            destination_type="webhook",
            display_name="displayName",
            google_drive_folder_id="googleDriveFolderId",
            s3_bucket="s3Bucket",
            s3_prefix="s3Prefix",
            tags=["string"],
            webhook_signing_enabled=True,
            webhook_url="webhookUrl",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_3(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="send",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_3(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="send",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_4(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="split",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_4(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="split",
            display_name="displayName",
            print_page_split_config={
                "next_function_id": "nextFunctionID",
                "next_function_name": "nextFunctionName",
            },
            semantic_page_split_config={
                "item_classes": [
                    {
                        "name": "name",
                        "description": "description",
                        "next_function_id": "nextFunctionID",
                        "next_function_name": "nextFunctionName",
                    }
                ]
            },
            split_type="print_page",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_4(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="split",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_4(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="split",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_5(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="join",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_5(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="join",
            description="description",
            display_name="displayName",
            join_type="standard",
            output_schema={},
            output_schema_name="outputSchemaName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_5(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="join",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_5(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="join",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_6(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="payload_shaping",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_6(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="payload_shaping",
            display_name="displayName",
            shaping_schema="shapingSchema",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_6(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="payload_shaping",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_6(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="payload_shaping",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_7(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="enrich",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_7(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="enrich",
            config={
                "steps": [
                    {
                        "source_field": "sourceField",
                        "target_field": "targetField",
                        "collection_name": "collectionName",
                        "endpoint_name": "endpointName",
                        "include_score": True,
                        "include_subcollections": True,
                        "score_threshold": 0,
                        "search_mode": "semantic",
                        "source": "collection",
                        "top_k": 1,
                    }
                ],
                "endpoints": [
                    {
                        "method": "GET",
                        "name": "name",
                        "url": "url",
                        "body_template": "bodyTemplate",
                        "headers": {},
                        "match_instructions": "matchInstructions",
                        "match_top_k": 1,
                        "max_candidates": 1,
                        "max_pages": 1,
                        "next_page_param": "nextPageParam",
                        "next_page_path": "nextPagePath",
                        "query_param": "queryParam",
                        "response_path": "responsePath",
                    }
                ],
            },
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_7(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="enrich",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_7(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="enrich",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_8(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="parse",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_8(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="parse",
            display_name="displayName",
            extra_config={"enable_bounding_boxes": True},
            parse_config={
                "default_bucket": "defaultBucket",
                "extract_entities": True,
                "link_across_documents": True,
                "schema": {},
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_8(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="parse",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_8(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="parse",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_9(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_9(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            render_config={
                "template": {
                    "base64": "base64",
                    "name": "name",
                }
            },
            type="render",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_9(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_9(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            render_config={"template": {"base64": "base64"}},
            type="render",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_10(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="evaluation",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_10(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="evaluation",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_10(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="evaluation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_10(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="evaluation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_11(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="read_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_11(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="read_memory",
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_11(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="read_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_11(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="read_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_12(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_12(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
            display_name="displayName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_12(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_12(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.create(
            function_name="functionName",
            type="write_memory",
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.retrieve(
            function_name="functionName",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.retrieve(
            function_name="functionName",
            include_extra_settings=True,
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.retrieve(
            function_name="functionName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.retrieve(
            function_name="functionName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `function_name` but received ''"):
            await async_client.functions.with_raw_response.retrieve(
                function_name="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_1(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="extract",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_1(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="extract",
            display_name="displayName",
            enable_bounding_boxes=True,
            function_name="functionName",
            output_schema={},
            output_schema_name="outputSchemaName",
            super_extract=True,
            tabular_chunking_enabled=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_1(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="extract",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_1(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="extract",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_1(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="extract",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_2(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="classify",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_2(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="classify",
            classifications=[
                {
                    "name": "name",
                    "description": "description",
                    "function_id": "functionID",
                    "function_name": "functionName",
                    "is_error_fallback": True,
                    "origin": {"email": {"patterns": ["string"]}},
                    "regex": {"patterns": ["string"]},
                }
            ],
            description="description",
            display_name="displayName",
            function_name="functionName",
            native_visual_input=True,
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_2(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="classify",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_2(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="classify",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_2(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="classify",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_3(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="send",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_3(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="send",
            destination_type="webhook",
            display_name="displayName",
            function_name="functionName",
            google_drive_folder_id="googleDriveFolderId",
            s3_bucket="s3Bucket",
            s3_prefix="s3Prefix",
            tags=["string"],
            webhook_signing_enabled=True,
            webhook_url="webhookUrl",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_3(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="send",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_3(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="send",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_3(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="send",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_4(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="split",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_4(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="split",
            display_name="displayName",
            function_name="functionName",
            print_page_split_config={
                "next_function_id": "nextFunctionID",
                "next_function_name": "nextFunctionName",
            },
            semantic_page_split_config={
                "item_classes": [
                    {
                        "name": "name",
                        "description": "description",
                        "next_function_id": "nextFunctionID",
                        "next_function_name": "nextFunctionName",
                    }
                ]
            },
            split_type="print_page",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_4(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="split",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_4(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="split",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_4(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="split",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_5(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="join",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_5(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="join",
            description="description",
            display_name="displayName",
            function_name="functionName",
            join_type="standard",
            output_schema={},
            output_schema_name="outputSchemaName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_5(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="join",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_5(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="join",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_5(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="join",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_6(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="payload_shaping",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_6(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="payload_shaping",
            display_name="displayName",
            function_name="functionName",
            shaping_schema="shapingSchema",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_6(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="payload_shaping",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_6(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="payload_shaping",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_6(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="payload_shaping",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_7(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="enrich",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_7(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="enrich",
            config={
                "steps": [
                    {
                        "source_field": "sourceField",
                        "target_field": "targetField",
                        "collection_name": "collectionName",
                        "endpoint_name": "endpointName",
                        "include_score": True,
                        "include_subcollections": True,
                        "score_threshold": 0,
                        "search_mode": "semantic",
                        "source": "collection",
                        "top_k": 1,
                    }
                ],
                "endpoints": [
                    {
                        "method": "GET",
                        "name": "name",
                        "url": "url",
                        "body_template": "bodyTemplate",
                        "headers": {},
                        "match_instructions": "matchInstructions",
                        "match_top_k": 1,
                        "max_candidates": 1,
                        "max_pages": 1,
                        "next_page_param": "nextPageParam",
                        "next_page_path": "nextPagePath",
                        "query_param": "queryParam",
                        "response_path": "responsePath",
                    }
                ],
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_7(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="enrich",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_7(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="enrich",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_7(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="enrich",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_8(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="parse",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_8(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="parse",
            display_name="displayName",
            extra_config={"enable_bounding_boxes": True},
            function_name="functionName",
            parse_config={
                "default_bucket": "defaultBucket",
                "extract_entities": True,
                "link_across_documents": True,
                "schema": {},
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_8(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="parse",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_8(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="parse",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_8(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="parse",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_9(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="render",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_9(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="render",
            display_name="displayName",
            function_name="functionName",
            render_config={
                "template": {
                    "base64": "base64",
                    "name": "name",
                }
            },
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_9(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="render",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_9(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="render",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_9(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="render",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_10(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="evaluation",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_10(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="evaluation",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_10(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="evaluation",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_10(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="evaluation",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_10(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="evaluation",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_11(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="read_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_11(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="read_memory",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_11(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="read_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_11(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="read_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_11(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="read_memory",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_overload_12(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="write_memory",
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params_overload_12(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.update(
            path_function_name="functionName",
            type="write_memory",
            display_name="displayName",
            function_name="functionName",
            tags=["string"],
            write_memory_config={
                "kind_name": "kindName",
                "kind_version_num": 0,
            },
        )
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_overload_12(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.update(
            path_function_name="functionName",
            type="write_memory",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_overload_12(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.update(
            path_function_name="functionName",
            type="write_memory",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_overload_12(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_function_name` but received ''"):
            await async_client.functions.with_raw_response.update(
                path_function_name="",
                type="write_memory",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.list()
        assert_matches_type(AsyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.list(
            display_name="displayName",
            ending_before="endingBefore",
            function_ids=["string"],
            function_names=["string"],
            include_extra_settings=True,
            limit=1,
            sort_order="asc",
            starting_after="startingAfter",
            tags=["string"],
            types=["transform"],
            workflow_ids=["string"],
            workflow_id_version_nums=["string"],
            workflow_names=["string"],
            workflow_name_version_nums=["string"],
        )
        assert_matches_type(AsyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(AsyncFunctionsPage[Function], function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(AsyncFunctionsPage[Function], function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.delete(
            "functionName",
        )
        assert function is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.delete(
            "functionName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert function is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.delete(
            "functionName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert function is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `function_name` but received ''"):
            await async_client.functions.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_compare_metrics(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.compare_metrics(
            function_name="invoice-extractor",
        )
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_compare_metrics_with_all_params(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.compare_metrics(
            function_name="invoice-extractor",
            baseline_version_num=2,
            comparison_version_num=3,
            is_regression=True,
        )
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_compare_metrics(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.compare_metrics(
            function_name="invoice-extractor",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_compare_metrics(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.compare_metrics(
            function_name="invoice-extractor",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionCompareMetricsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_estimate_review_requirements(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.estimate_review_requirements(
            function_name="invoice-extractor",
        )
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_estimate_review_requirements_with_all_params(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.estimate_review_requirements(
            function_name="invoice-extractor",
            confidence_levels=[0],
            confidence_method="wald",
            function_version_num=2,
            is_regression=True,
            margin_of_error=0.05,
            threshold_max=0,
            threshold_min=0,
            threshold_step=0.001,
        )
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_estimate_review_requirements(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.estimate_review_requirements(
            function_name="invoice-extractor",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_estimate_review_requirements(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.estimate_review_requirements(
            function_name="invoice-extractor",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionEstimateReviewRequirementsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_metrics(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.get_metrics()
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_metrics_with_all_params(self, async_client: AsyncBem) -> None:
        function = await async_client.functions.get_metrics(
            display_name="displayName",
            ending_before="endingBefore",
            function_ids=["string"],
            function_names=["string"],
            limit=1,
            sort_order="asc",
            starting_after="startingAfter",
            tags=["string"],
            types=["transform"],
            workflow_ids=["string"],
            workflow_id_version_nums=["string"],
            workflow_names=["string"],
            workflow_name_version_nums=["string"],
        )
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_metrics(self, async_client: AsyncBem) -> None:
        response = await async_client.functions.with_raw_response.get_metrics()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        function = await response.parse()
        assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_metrics(self, async_client: AsyncBem) -> None:
        async with async_client.functions.with_streaming_response.get_metrics() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            function = await response.parse()
            assert_matches_type(FunctionGetMetricsResponse, function, path=["response"])

        assert cast(Any, response.is_closed) is True
