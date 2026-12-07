# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .versions import (
    VersionsResource,
    AsyncVersionsResource,
    VersionsResourceWithRawResponse,
    AsyncVersionsResourceWithRawResponse,
    VersionsResourceWithStreamingResponse,
    AsyncVersionsResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncMemoryKindsPage, AsyncMemoryKindsPage
from ...._base_client import AsyncPaginator, make_request_options
from ....types.structured_memory import kind_list_params, kind_create_params
from ....types.structured_memory.memory_kind import MemoryKind
from ....types.structured_memory.memory_kind_file_rule_param import MemoryKindFileRuleParam

__all__ = ["KindsResource", "AsyncKindsResource"]


class KindsResource(SyncAPIResource):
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
    def versions(self) -> VersionsResource:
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
        return VersionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> KindsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return KindsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> KindsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return KindsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        attributes_schema: object,
        name: str,
        file: MemoryKindFileRuleParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKind:
        """
        Create a kind and its version 1.

        Args:
          attributes_schema: JSON Schema that the `attributes` of every entry of version 1 must match. The
              root must be an object, and the schema follows the same rules as an Extract
              function's `outputSchema`. A schema that breaks these rules returns `400` with
              `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.

              Responses return the schema's object keys in storage order, which can differ
              from the order you sent.

          name: Name of the kind: 1 to 128 letters, digits, underscores, or hyphens. A kind with
              the same name returns `409` with `MEMORY_KIND_NAME_TAKEN`.

          file: File rule of version 1. Omit it when entries of this version hold no file. Set
              it, with the accepted types in `inputTypes`, when every entry of this version
              must hold one file.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v3/structured-memory/kinds",
            body=maybe_transform(
                {
                    "attributes_schema": attributes_schema,
                    "name": name,
                    "file": file,
                },
                kind_create_params.KindCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKind,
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
    ) -> SyncMemoryKindsPage[MemoryKind]:
        """
        List Memory Kinds

        Args:
          ending_before: Cursor: return kinds whose `name` sorts before this kind name.

          limit: Maximum number of kinds to return: 1 to 100. Default 50.

          starting_after: Cursor: return kinds whose `name` sorts after this kind name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v3/structured-memory/kinds",
            page=SyncMemoryKindsPage[MemoryKind],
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
                    kind_list_params.KindListParams,
                ),
            ),
            model=MemoryKind,
        )


class AsyncKindsResource(AsyncAPIResource):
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
    def versions(self) -> AsyncVersionsResource:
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
        return AsyncVersionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncKindsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncKindsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncKindsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return AsyncKindsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        attributes_schema: object,
        name: str,
        file: MemoryKindFileRuleParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKind:
        """
        Create a kind and its version 1.

        Args:
          attributes_schema: JSON Schema that the `attributes` of every entry of version 1 must match. The
              root must be an object, and the schema follows the same rules as an Extract
              function's `outputSchema`. A schema that breaks these rules returns `400` with
              `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.

              Responses return the schema's object keys in storage order, which can differ
              from the order you sent.

          name: Name of the kind: 1 to 128 letters, digits, underscores, or hyphens. A kind with
              the same name returns `409` with `MEMORY_KIND_NAME_TAKEN`.

          file: File rule of version 1. Omit it when entries of this version hold no file. Set
              it, with the accepted types in `inputTypes`, when every entry of this version
              must hold one file.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v3/structured-memory/kinds",
            body=await async_maybe_transform(
                {
                    "attributes_schema": attributes_schema,
                    "name": name,
                    "file": file,
                },
                kind_create_params.KindCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKind,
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
    ) -> AsyncPaginator[MemoryKind, AsyncMemoryKindsPage[MemoryKind]]:
        """
        List Memory Kinds

        Args:
          ending_before: Cursor: return kinds whose `name` sorts before this kind name.

          limit: Maximum number of kinds to return: 1 to 100. Default 50.

          starting_after: Cursor: return kinds whose `name` sorts after this kind name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v3/structured-memory/kinds",
            page=AsyncMemoryKindsPage[MemoryKind],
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
                    kind_list_params.KindListParams,
                ),
            ),
            model=MemoryKind,
        )


class KindsResourceWithRawResponse:
    def __init__(self, kinds: KindsResource) -> None:
        self._kinds = kinds

        self.create = to_raw_response_wrapper(
            kinds.create,
        )
        self.list = to_raw_response_wrapper(
            kinds.list,
        )

    @cached_property
    def versions(self) -> VersionsResourceWithRawResponse:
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
        return VersionsResourceWithRawResponse(self._kinds.versions)


class AsyncKindsResourceWithRawResponse:
    def __init__(self, kinds: AsyncKindsResource) -> None:
        self._kinds = kinds

        self.create = async_to_raw_response_wrapper(
            kinds.create,
        )
        self.list = async_to_raw_response_wrapper(
            kinds.list,
        )

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithRawResponse:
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
        return AsyncVersionsResourceWithRawResponse(self._kinds.versions)


class KindsResourceWithStreamingResponse:
    def __init__(self, kinds: KindsResource) -> None:
        self._kinds = kinds

        self.create = to_streamed_response_wrapper(
            kinds.create,
        )
        self.list = to_streamed_response_wrapper(
            kinds.list,
        )

    @cached_property
    def versions(self) -> VersionsResourceWithStreamingResponse:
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
        return VersionsResourceWithStreamingResponse(self._kinds.versions)


class AsyncKindsResourceWithStreamingResponse:
    def __init__(self, kinds: AsyncKindsResource) -> None:
        self._kinds = kinds

        self.create = async_to_streamed_response_wrapper(
            kinds.create,
        )
        self.list = async_to_streamed_response_wrapper(
            kinds.list,
        )

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithStreamingResponse:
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
        return AsyncVersionsResourceWithStreamingResponse(self._kinds.versions)
