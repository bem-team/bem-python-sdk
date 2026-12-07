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
from ...pagination import SyncMemoryBucketsPage, AsyncMemoryBucketsPage
from ..._base_client import AsyncPaginator, make_request_options
from ...types.structured_memory import bucket_list_params, bucket_create_params
from ...types.structured_memory.memory_bucket import MemoryBucket

__all__ = ["BucketsResource", "AsyncBucketsResource"]


class BucketsResource(SyncAPIResource):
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
    def with_raw_response(self) -> BucketsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return BucketsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BucketsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return BucketsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        key: str,
        display_name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryBucket:
        """
        Create a Memory Bucket

        Args:
          key: Key of the bucket: 1 to 128 letters, digits, underscores, or hyphens. A live
              bucket with the same key returns `409` with `MEMORY_BUCKET_KEY_TAKEN`.

          display_name: Optional human-readable name of the bucket.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v3/structured-memory/buckets",
            body=maybe_transform(
                {
                    "key": key,
                    "display_name": display_name,
                },
                bucket_create_params.BucketCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryBucket,
        )

    def retrieve(
        self,
        bucket_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryBucket:
        """
        Get a Memory Bucket

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        return self._get(
            path_template("/v3/structured-memory/buckets/{bucket_key}", bucket_key=bucket_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryBucket,
        )

    def list(
        self,
        *,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncMemoryBucketsPage[MemoryBucket]:
        """
        List Memory Buckets

        Args:
          ending_before: Cursor: return buckets whose `key` sorts before this bucket key.

          limit: Maximum number of buckets to return: 1 to 100. Default 50.

          starting_after: Cursor: return buckets whose `key` sorts after this bucket key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v3/structured-memory/buckets",
            page=SyncMemoryBucketsPage[MemoryBucket],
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
                    bucket_list_params.BucketListParams,
                ),
            ),
            model=MemoryBucket,
        )

    def delete(
        self,
        bucket_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete a bucket and every live entry in it.

        The bucket key becomes free for a
        new bucket.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v3/structured-memory/buckets/{bucket_key}", bucket_key=bucket_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncBucketsResource(AsyncAPIResource):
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
    def with_raw_response(self) -> AsyncBucketsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncBucketsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBucketsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return AsyncBucketsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        key: str,
        display_name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryBucket:
        """
        Create a Memory Bucket

        Args:
          key: Key of the bucket: 1 to 128 letters, digits, underscores, or hyphens. A live
              bucket with the same key returns `409` with `MEMORY_BUCKET_KEY_TAKEN`.

          display_name: Optional human-readable name of the bucket.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v3/structured-memory/buckets",
            body=await async_maybe_transform(
                {
                    "key": key,
                    "display_name": display_name,
                },
                bucket_create_params.BucketCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryBucket,
        )

    async def retrieve(
        self,
        bucket_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryBucket:
        """
        Get a Memory Bucket

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        return await self._get(
            path_template("/v3/structured-memory/buckets/{bucket_key}", bucket_key=bucket_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryBucket,
        )

    def list(
        self,
        *,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[MemoryBucket, AsyncMemoryBucketsPage[MemoryBucket]]:
        """
        List Memory Buckets

        Args:
          ending_before: Cursor: return buckets whose `key` sorts before this bucket key.

          limit: Maximum number of buckets to return: 1 to 100. Default 50.

          starting_after: Cursor: return buckets whose `key` sorts after this bucket key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v3/structured-memory/buckets",
            page=AsyncMemoryBucketsPage[MemoryBucket],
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
                    bucket_list_params.BucketListParams,
                ),
            ),
            model=MemoryBucket,
        )

    async def delete(
        self,
        bucket_key: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete a bucket and every live entry in it.

        The bucket key becomes free for a
        new bucket.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not bucket_key:
            raise ValueError(f"Expected a non-empty value for `bucket_key` but received {bucket_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v3/structured-memory/buckets/{bucket_key}", bucket_key=bucket_key),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class BucketsResourceWithRawResponse:
    def __init__(self, buckets: BucketsResource) -> None:
        self._buckets = buckets

        self.create = to_raw_response_wrapper(
            buckets.create,
        )
        self.retrieve = to_raw_response_wrapper(
            buckets.retrieve,
        )
        self.list = to_raw_response_wrapper(
            buckets.list,
        )
        self.delete = to_raw_response_wrapper(
            buckets.delete,
        )


class AsyncBucketsResourceWithRawResponse:
    def __init__(self, buckets: AsyncBucketsResource) -> None:
        self._buckets = buckets

        self.create = async_to_raw_response_wrapper(
            buckets.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            buckets.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            buckets.list,
        )
        self.delete = async_to_raw_response_wrapper(
            buckets.delete,
        )


class BucketsResourceWithStreamingResponse:
    def __init__(self, buckets: BucketsResource) -> None:
        self._buckets = buckets

        self.create = to_streamed_response_wrapper(
            buckets.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            buckets.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            buckets.list,
        )
        self.delete = to_streamed_response_wrapper(
            buckets.delete,
        )


class AsyncBucketsResourceWithStreamingResponse:
    def __init__(self, buckets: AsyncBucketsResource) -> None:
        self._buckets = buckets

        self.create = async_to_streamed_response_wrapper(
            buckets.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            buckets.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            buckets.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            buckets.delete,
        )
