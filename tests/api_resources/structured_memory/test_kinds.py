# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from bem import Bem, AsyncBem
from tests.utils import assert_matches_type
from bem.pagination import SyncMemoryKindsPage, AsyncMemoryKindsPage
from bem.types.structured_memory import MemoryKind

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestKinds:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Bem) -> None:
        kind = client.structured_memory.kinds.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        )
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Bem) -> None:
        kind = client.structured_memory.kinds.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
            file={"input_types": ["pdf"]},
        )
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Bem) -> None:
        response = client.structured_memory.kinds.with_raw_response.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        kind = response.parse()
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Bem) -> None:
        with client.structured_memory.kinds.with_streaming_response.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            kind = response.parse()
            assert_matches_type(MemoryKind, kind, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Bem) -> None:
        kind = client.structured_memory.kinds.list()
        assert_matches_type(SyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Bem) -> None:
        kind = client.structured_memory.kinds.list(
            ending_before="endingBefore",
            limit=0,
            starting_after="startingAfter",
        )
        assert_matches_type(SyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Bem) -> None:
        response = client.structured_memory.kinds.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        kind = response.parse()
        assert_matches_type(SyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Bem) -> None:
        with client.structured_memory.kinds.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            kind = response.parse()
            assert_matches_type(SyncMemoryKindsPage[MemoryKind], kind, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncKinds:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncBem) -> None:
        kind = await async_client.structured_memory.kinds.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        )
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncBem) -> None:
        kind = await async_client.structured_memory.kinds.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
            file={"input_types": ["pdf"]},
        )
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.kinds.with_raw_response.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        kind = await response.parse()
        assert_matches_type(MemoryKind, kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.kinds.with_streaming_response.create(
            attributes_schema={
                "type": "object",
                "properties": {
                    "invoiceNumber": {"type": "string"},
                    "totalAmount": {"type": "number"},
                },
                "required": ["invoiceNumber", "totalAmount"],
            },
            name="invoice",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            kind = await response.parse()
            assert_matches_type(MemoryKind, kind, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncBem) -> None:
        kind = await async_client.structured_memory.kinds.list()
        assert_matches_type(AsyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBem) -> None:
        kind = await async_client.structured_memory.kinds.list(
            ending_before="endingBefore",
            limit=0,
            starting_after="startingAfter",
        )
        assert_matches_type(AsyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.kinds.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        kind = await response.parse()
        assert_matches_type(AsyncMemoryKindsPage[MemoryKind], kind, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.kinds.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            kind = await response.parse()
            assert_matches_type(AsyncMemoryKindsPage[MemoryKind], kind, path=["response"])

        assert cast(Any, response.is_closed) is True
