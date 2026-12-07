# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from bem import Bem, AsyncBem
from tests.utils import assert_matches_type
from bem.pagination import SyncMemoryEntriesPage, AsyncMemoryEntriesPage
from bem.types.structured_memory import MemoryEntry

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEntries:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Bem) -> None:
        entry = client.structured_memory.entries.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Bem) -> None:
        entry = client.structured_memory.entries.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
            file={
                "input_content": "inputContent",
                "input_type": "pdf",
                "name": "name",
            },
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Bem) -> None:
        response = client.structured_memory.entries.with_raw_response.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = response.parse()
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Bem) -> None:
        with client.structured_memory.entries.with_streaming_response.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = response.parse()
            assert_matches_type(MemoryEntry, entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            client.structured_memory.entries.with_raw_response.create(
                bucket_key="",
                attributes={
                    "invoiceNumber": "INV-2041",
                    "totalAmount": 1250.5,
                },
                key="INV-2041",
                kind_name="invoice",
                kind_version_num=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Bem) -> None:
        entry = client.structured_memory.entries.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Bem) -> None:
        response = client.structured_memory.entries.with_raw_response.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = response.parse()
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Bem) -> None:
        with client.structured_memory.entries.with_streaming_response.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = response.parse()
            assert_matches_type(MemoryEntry, entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="entryKey",
                bucket_key="",
                kind_name="kindName",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="entryKey",
                bucket_key="bucketKey",
                kind_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `entry_key` but received ''"):
            client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="",
                bucket_key="bucketKey",
                kind_name="kindName",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Bem) -> None:
        entry = client.structured_memory.entries.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        )
        assert_matches_type(SyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Bem) -> None:
        entry = client.structured_memory.entries.list(
            kind_name="kindName",
            bucket_key="bucketKey",
            ending_before="endingBefore",
            limit=0,
            starting_after="startingAfter",
        )
        assert_matches_type(SyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Bem) -> None:
        response = client.structured_memory.entries.with_raw_response.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = response.parse()
        assert_matches_type(SyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Bem) -> None:
        with client.structured_memory.entries.with_streaming_response.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = response.parse()
            assert_matches_type(SyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            client.structured_memory.entries.with_raw_response.list(
                kind_name="kindName",
                bucket_key="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            client.structured_memory.entries.with_raw_response.list(
                kind_name="",
                bucket_key="bucketKey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Bem) -> None:
        entry = client.structured_memory.entries.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )
        assert entry is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Bem) -> None:
        response = client.structured_memory.entries.with_raw_response.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = response.parse()
        assert entry is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Bem) -> None:
        with client.structured_memory.entries.with_streaming_response.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = response.parse()
            assert entry is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            client.structured_memory.entries.with_raw_response.delete(
                entry_key="entryKey",
                bucket_key="",
                kind_name="kindName",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            client.structured_memory.entries.with_raw_response.delete(
                entry_key="entryKey",
                bucket_key="bucketKey",
                kind_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `entry_key` but received ''"):
            client.structured_memory.entries.with_raw_response.delete(
                entry_key="",
                bucket_key="bucketKey",
                kind_name="kindName",
            )


class TestAsyncEntries:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
            file={
                "input_content": "inputContent",
                "input_type": "pdf",
                "name": "name",
            },
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.entries.with_raw_response.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = await response.parse()
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.entries.with_streaming_response.create(
            bucket_key="bucketKey",
            attributes={
                "invoiceNumber": "INV-2041",
                "totalAmount": 1250.5,
            },
            key="INV-2041",
            kind_name="invoice",
            kind_version_num=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = await response.parse()
            assert_matches_type(MemoryEntry, entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.create(
                bucket_key="",
                attributes={
                    "invoiceNumber": "INV-2041",
                    "totalAmount": 1250.5,
                },
                key="INV-2041",
                kind_name="invoice",
                kind_version_num=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.entries.with_raw_response.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = await response.parse()
        assert_matches_type(MemoryEntry, entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.entries.with_streaming_response.retrieve(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = await response.parse()
            assert_matches_type(MemoryEntry, entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="entryKey",
                bucket_key="",
                kind_name="kindName",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="entryKey",
                bucket_key="bucketKey",
                kind_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `entry_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.retrieve(
                entry_key="",
                bucket_key="bucketKey",
                kind_name="kindName",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        )
        assert_matches_type(AsyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.list(
            kind_name="kindName",
            bucket_key="bucketKey",
            ending_before="endingBefore",
            limit=0,
            starting_after="startingAfter",
        )
        assert_matches_type(AsyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.entries.with_raw_response.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = await response.parse()
        assert_matches_type(AsyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.entries.with_streaming_response.list(
            kind_name="kindName",
            bucket_key="bucketKey",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = await response.parse()
            assert_matches_type(AsyncMemoryEntriesPage[MemoryEntry], entry, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.list(
                kind_name="kindName",
                bucket_key="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.list(
                kind_name="",
                bucket_key="bucketKey",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncBem) -> None:
        entry = await async_client.structured_memory.entries.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )
        assert entry is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.entries.with_raw_response.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        entry = await response.parse()
        assert entry is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.entries.with_streaming_response.delete(
            entry_key="entryKey",
            bucket_key="bucketKey",
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            entry = await response.parse()
            assert entry is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `bucket_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.delete(
                entry_key="entryKey",
                bucket_key="",
                kind_name="kindName",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.delete(
                entry_key="entryKey",
                bucket_key="bucketKey",
                kind_name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `entry_key` but received ''"):
            await async_client.structured_memory.entries.with_raw_response.delete(
                entry_key="",
                bucket_key="bucketKey",
                kind_name="kindName",
            )
