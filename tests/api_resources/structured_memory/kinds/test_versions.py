# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from bem import Bem, AsyncBem
from tests.utils import assert_matches_type
from bem.types.structured_memory.kinds import MemoryKindVersion

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVersions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Bem) -> None:
        version = client.structured_memory.kinds.versions.create(
            kind_name="kindName",
            attributes_schema={},
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Bem) -> None:
        version = client.structured_memory.kinds.versions.create(
            kind_name="kindName",
            attributes_schema={},
            file={"input_types": ["pdf"]},
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Bem) -> None:
        response = client.structured_memory.kinds.versions.with_raw_response.create(
            kind_name="kindName",
            attributes_schema={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Bem) -> None:
        with client.structured_memory.kinds.versions.with_streaming_response.create(
            kind_name="kindName",
            attributes_schema={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(MemoryKindVersion, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            client.structured_memory.kinds.versions.with_raw_response.create(
                kind_name="",
                attributes_schema={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Bem) -> None:
        version = client.structured_memory.kinds.versions.retrieve(
            version_num=0,
            kind_name="kindName",
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Bem) -> None:
        response = client.structured_memory.kinds.versions.with_raw_response.retrieve(
            version_num=0,
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Bem) -> None:
        with client.structured_memory.kinds.versions.with_streaming_response.retrieve(
            version_num=0,
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(MemoryKindVersion, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Bem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            client.structured_memory.kinds.versions.with_raw_response.retrieve(
                version_num=0,
                kind_name="",
            )


class TestAsyncVersions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncBem) -> None:
        version = await async_client.structured_memory.kinds.versions.create(
            kind_name="kindName",
            attributes_schema={},
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncBem) -> None:
        version = await async_client.structured_memory.kinds.versions.create(
            kind_name="kindName",
            attributes_schema={},
            file={"input_types": ["pdf"]},
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.kinds.versions.with_raw_response.create(
            kind_name="kindName",
            attributes_schema={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.kinds.versions.with_streaming_response.create(
            kind_name="kindName",
            attributes_schema={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(MemoryKindVersion, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            await async_client.structured_memory.kinds.versions.with_raw_response.create(
                kind_name="",
                attributes_schema={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBem) -> None:
        version = await async_client.structured_memory.kinds.versions.retrieve(
            version_num=0,
            kind_name="kindName",
        )
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBem) -> None:
        response = await async_client.structured_memory.kinds.versions.with_raw_response.retrieve(
            version_num=0,
            kind_name="kindName",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(MemoryKindVersion, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBem) -> None:
        async with async_client.structured_memory.kinds.versions.with_streaming_response.retrieve(
            version_num=0,
            kind_name="kindName",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(MemoryKindVersion, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBem) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `kind_name` but received ''"):
            await async_client.structured_memory.kinds.versions.with_raw_response.retrieve(
                version_num=0,
                kind_name="",
            )
