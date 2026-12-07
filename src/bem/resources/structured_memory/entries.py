# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncMemoryEntriesPage, AsyncMemoryEntriesPage
from ..._base_client import AsyncPaginator, make_request_options
from ...types.structured_memory import entry_list_params, entry_create_params
from ...types.structured_memory.memory_entry import MemoryEntry

__all__ = ["EntriesResource", "AsyncEntriesResource"]


class EntriesResource(SyncAPIResource):
    """
    Structured Memory stores typed records, called entries, that a workflow can read
    as context and write as results.

    - A **bucket** groups entries under a key you choose, such as one bucket per
      supplier (`supplier-1042`).
    - A **kind** names a category of entry, such as `supplier-profile` or `invoice`.
      Each kind has numbered versions. A version fixes the JSON Schema that entry
      `attributes` must match, and its file rule says whether each entry holds one
      file (a PDF or an image).
    - An **entry** is identified by its bucket, its kind, and its key (`INV-2041`).
      Entries are write-once: to replace one, delete it and create it again.

    A workflow uses memory through two function types. A `read_memory` node sends
    the entries a call selects to an Extract as context. A `write_memory` node saves
    the Extract output as a new entry and produces a `write_memory` event. A call
    names what it reads and where it writes in its `memory` input, with Memory URIs
    such as `bem://memory/buckets/supplier-1042?kind=invoice`.

    Lists page by key: pass the last `key` (or `name` for kinds) of a page as
    `startingAfter` to get the next page, or the first as `endingBefore` to get
    the previous page. `limit` is 1 to 100, default 50.

    A failed request returns a body such as
    `{"error": "memory bucket \"supplier-1042\" not found", "code": "MEMORY_BUCKET_NOT_FOUND"}`.
    `MemoryErrorV3` lists the codes.
    """

    @cached_property
    def with_raw_response(self) -> EntriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return EntriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EntriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return EntriesResourceWithStreamingResponse(self)

    def create(
        self,
        bucket_key: str,
        *,
        attributes: object,
        key: str,
        kind_name: str,
        kind_version_num: int,
        file: entry_create_params.File | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryEntry:
        """Create an entry in a bucket.

        The attributes must match the schema of the kind
        version named in the body, and the kind version's file rule decides whether the
        entry holds a file.

        Send the body as JSON, with the file base64-encoded in `file.inputContent`. An
        entry is write-once: no request changes it after it is saved.

        Args:
          attributes: Attributes of the entry. They must match the kind version's `attributesSchema`,
              or the request returns `400` with `MEMORY_ATTRIBUTES_INVALID`.

          key: Key of the entry: 1 to 256 letters, digits, underscores, hyphens, or periods,
              other than `.` and `..`. A live entry of the same kind with the same key in the
              bucket returns `409` with `MEMORY_IDENTITY_OCCUPIED`.

          kind_name: Name of the entry's kind. An unknown kind returns `400` with
              `MEMORY_KIND_NOT_FOUND`.

          kind_version_num: Number of the kind version the attributes must match. An unknown version returns
              `400` with `MEMORY_KIND_VERSION_NOT_FOUND`.

          file: File of the entry. Required when the kind version has a file rule, and refused
              when it has none; either mistake returns `400` with `MEMORY_FILE_INVALID`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        return self._post(
            path_template("/v3/structured-memory/buckets/{bucket_key}/entries", bucket_key=bucket_key),
            body=maybe_transform(
                {
                    "attributes": attributes,
                    "key": key,
                    "kind_name": kind_name,
                    "kind_version_num": kind_version_num,
                    "file": file,
                },
                entry_create_params.EntryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryEntry,
        )

    def retrieve(
        self,
        entry_key: str,
        *,
        bucket_key: str,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryEntry:
        """
        Get a Memory Entry

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        if not entry_key:
            raise ValueError(f"Expected a non-empty value for `entry_key` but received {entry_key!r}")
        return self._get(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries/{entry_key}",
                bucket_key=bucket_key,
                kind_name=kind_name,
                entry_key=entry_key,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryEntry,
        )

    def list(
        self,
        kind_name: str,
        *,
        bucket_key: str,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMemoryEntriesPage[MemoryEntry]:
        """
        List Memory Entries

        Args:
          ending_before: Cursor: return entries whose `key` sorts before this entry key.

          limit: Maximum number of entries to return: 1 to 100. Default 50.

          starting_after: Cursor: return entries whose `key` sorts after this entry key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return self._get_api_list(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries",
                bucket_key=bucket_key,
                kind_name=kind_name,
            ),
            page=SyncMemoryEntriesPage[MemoryEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "ending_before": ending_before,
                        "limit": limit,
                        "starting_after": starting_after,
                    },
                    entry_list_params.EntryListParams,
                ),
            ),
            model=MemoryEntry,
        )

    def delete(
        self,
        entry_key: str,
        *,
        bucket_key: str,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an entry.

        Its key becomes free for a new entry of the same kind in the
        bucket.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        if not entry_key:
            raise ValueError(f"Expected a non-empty value for `entry_key` but received {entry_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries/{entry_key}",
                bucket_key=bucket_key,
                kind_name=kind_name,
                entry_key=entry_key,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncEntriesResource(AsyncAPIResource):
    """
    Structured Memory stores typed records, called entries, that a workflow can read
    as context and write as results.

    - A **bucket** groups entries under a key you choose, such as one bucket per
      supplier (`supplier-1042`).
    - A **kind** names a category of entry, such as `supplier-profile` or `invoice`.
      Each kind has numbered versions. A version fixes the JSON Schema that entry
      `attributes` must match, and its file rule says whether each entry holds one
      file (a PDF or an image).
    - An **entry** is identified by its bucket, its kind, and its key (`INV-2041`).
      Entries are write-once: to replace one, delete it and create it again.

    A workflow uses memory through two function types. A `read_memory` node sends
    the entries a call selects to an Extract as context. A `write_memory` node saves
    the Extract output as a new entry and produces a `write_memory` event. A call
    names what it reads and where it writes in its `memory` input, with Memory URIs
    such as `bem://memory/buckets/supplier-1042?kind=invoice`.

    Lists page by key: pass the last `key` (or `name` for kinds) of a page as
    `startingAfter` to get the next page, or the first as `endingBefore` to get
    the previous page. `limit` is 1 to 100, default 50.

    A failed request returns a body such as
    `{"error": "memory bucket \"supplier-1042\" not found", "code": "MEMORY_BUCKET_NOT_FOUND"}`.
    `MemoryErrorV3` lists the codes.
    """

    @cached_property
    def with_raw_response(self) -> AsyncEntriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncEntriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEntriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return AsyncEntriesResourceWithStreamingResponse(self)

    async def create(
        self,
        bucket_key: str,
        *,
        attributes: object,
        key: str,
        kind_name: str,
        kind_version_num: int,
        file: entry_create_params.File | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryEntry:
        """Create an entry in a bucket.

        The attributes must match the schema of the kind
        version named in the body, and the kind version's file rule decides whether the
        entry holds a file.

        Send the body as JSON, with the file base64-encoded in `file.inputContent`. An
        entry is write-once: no request changes it after it is saved.

        Args:
          attributes: Attributes of the entry. They must match the kind version's `attributesSchema`,
              or the request returns `400` with `MEMORY_ATTRIBUTES_INVALID`.

          key: Key of the entry: 1 to 256 letters, digits, underscores, hyphens, or periods,
              other than `.` and `..`. A live entry of the same kind with the same key in the
              bucket returns `409` with `MEMORY_IDENTITY_OCCUPIED`.

          kind_name: Name of the entry's kind. An unknown kind returns `400` with
              `MEMORY_KIND_NOT_FOUND`.

          kind_version_num: Number of the kind version the attributes must match. An unknown version returns
              `400` with `MEMORY_KIND_VERSION_NOT_FOUND`.

          file: File of the entry. Required when the kind version has a file rule, and refused
              when it has none; either mistake returns `400` with `MEMORY_FILE_INVALID`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        return await self._post(
            path_template("/v3/structured-memory/buckets/{bucket_key}/entries", bucket_key=bucket_key),
            body=await async_maybe_transform(
                {
                    "attributes": attributes,
                    "key": key,
                    "kind_name": kind_name,
                    "kind_version_num": kind_version_num,
                    "file": file,
                },
                entry_create_params.EntryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryEntry,
        )

    async def retrieve(
        self,
        entry_key: str,
        *,
        bucket_key: str,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryEntry:
        """
        Get a Memory Entry

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        if not entry_key:
            raise ValueError(f"Expected a non-empty value for `entry_key` but received {entry_key!r}")
        return await self._get(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries/{entry_key}",
                bucket_key=bucket_key,
                kind_name=kind_name,
                entry_key=entry_key,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryEntry,
        )

    def list(
        self,
        kind_name: str,
        *,
        bucket_key: str,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[MemoryEntry, AsyncMemoryEntriesPage[MemoryEntry]]:
        """
        List Memory Entries

        Args:
          ending_before: Cursor: return entries whose `key` sorts before this entry key.

          limit: Maximum number of entries to return: 1 to 100. Default 50.

          starting_after: Cursor: return entries whose `key` sorts after this entry key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return self._get_api_list(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries",
                bucket_key=bucket_key,
                kind_name=kind_name,
            ),
            page=AsyncMemoryEntriesPage[MemoryEntry],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "ending_before": ending_before,
                        "limit": limit,
                        "starting_after": starting_after,
                    },
                    entry_list_params.EntryListParams,
                ),
            ),
            model=MemoryEntry,
        )

    async def delete(
        self,
        entry_key: str,
        *,
        bucket_key: str,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an entry.

        Its key becomes free for a new entry of the same kind in the
        bucket.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        if not entry_key:
            raise ValueError(f"Expected a non-empty value for `entry_key` but received {entry_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/v3/structured-memory/buckets/{bucket_key}/kinds/{kind_name}/entries/{entry_key}",
                bucket_key=bucket_key,
                kind_name=kind_name,
                entry_key=entry_key,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class EntriesResourceWithRawResponse:
    def __init__(self, entries: EntriesResource) -> None:
        self._entries = entries

        self.create = to_raw_response_wrapper(
            entries.create,
        )
        self.retrieve = to_raw_response_wrapper(
            entries.retrieve,
        )
        self.list = to_raw_response_wrapper(
            entries.list,
        )
        self.delete = to_raw_response_wrapper(
            entries.delete,
        )


class AsyncEntriesResourceWithRawResponse:
    def __init__(self, entries: AsyncEntriesResource) -> None:
        self._entries = entries

        self.create = async_to_raw_response_wrapper(
            entries.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            entries.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            entries.list,
        )
        self.delete = async_to_raw_response_wrapper(
            entries.delete,
        )


class EntriesResourceWithStreamingResponse:
    def __init__(self, entries: EntriesResource) -> None:
        self._entries = entries

        self.create = to_streamed_response_wrapper(
            entries.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            entries.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            entries.list,
        )
        self.delete = to_streamed_response_wrapper(
            entries.delete,
        )


class AsyncEntriesResourceWithStreamingResponse:
    def __init__(self, entries: AsyncEntriesResource) -> None:
        self._entries = entries

        self.create = async_to_streamed_response_wrapper(
            entries.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            entries.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            entries.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            entries.delete,
        )
