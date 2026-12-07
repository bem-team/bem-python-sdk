# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.structured_memory.kinds import version_create_params
from ....types.structured_memory.kinds.memory_kind_version import MemoryKindVersion
from ....types.structured_memory.memory_kind_file_rule_param import MemoryKindFileRuleParam

__all__ = ["VersionsResource", "AsyncVersionsResource"]


class VersionsResource(SyncAPIResource):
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
    def with_raw_response(self) -> VersionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return VersionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VersionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return VersionsResourceWithStreamingResponse(self)

    def create(
        self,
        kind_name: str,
        *,
        attributes_schema: object,
        file: MemoryKindFileRuleParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKindVersion:
        """Create the next version of a kind.

        The new version's number is the kind's
        `latestVersionNum` plus one. Existing entries keep the version they were saved
        under.

        Args:
          attributes_schema: JSON Schema that the `attributes` of every entry of the new version must match.
              The root must be an object, and the schema follows the same rules as an Extract
              function's `outputSchema`. A schema that breaks these rules returns `400` with
              `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.

          file: File rule of the new version. Omit it when entries of this version hold no file.
              Set it, with the accepted types in `inputTypes`, when every entry of this
              version must hold one file.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return self._post(
            path_template("/v3/structured-memory/kinds/{kind_name}/versions", kind_name=kind_name),
            body=maybe_transform(
                {
                    "attributes_schema": attributes_schema,
                    "file": file,
                },
                version_create_params.VersionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKindVersion,
        )

    def retrieve(
        self,
        version_num: int,
        *,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKindVersion:
        """
        Get a Memory Kind Version

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return self._get(
            path_template(
                "/v3/structured-memory/kinds/{kind_name}/versions/{version_num}",
                kind_name=kind_name,
                version_num=version_num,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKindVersion,
        )


class AsyncVersionsResource(AsyncAPIResource):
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
    def with_raw_response(self) -> AsyncVersionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncVersionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVersionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return AsyncVersionsResourceWithStreamingResponse(self)

    async def create(
        self,
        kind_name: str,
        *,
        attributes_schema: object,
        file: MemoryKindFileRuleParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKindVersion:
        """Create the next version of a kind.

        The new version's number is the kind's
        `latestVersionNum` plus one. Existing entries keep the version they were saved
        under.

        Args:
          attributes_schema: JSON Schema that the `attributes` of every entry of the new version must match.
              The root must be an object, and the schema follows the same rules as an Extract
              function's `outputSchema`. A schema that breaks these rules returns `400` with
              `MEMORY_REQUEST_INVALID`, and `error` names `attributesSchema`.

          file: File rule of the new version. Omit it when entries of this version hold no file.
              Set it, with the accepted types in `inputTypes`, when every entry of this
              version must hold one file.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return await self._post(
            path_template("/v3/structured-memory/kinds/{kind_name}/versions", kind_name=kind_name),
            body=await async_maybe_transform(
                {
                    "attributes_schema": attributes_schema,
                    "file": file,
                },
                version_create_params.VersionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKindVersion,
        )

    async def retrieve(
        self,
        version_num: int,
        *,
        kind_name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemoryKindVersion:
        """
        Get a Memory Kind Version

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not kind_name:
            raise ValueError(f"Expected a non-empty value for `kind_name` but received {kind_name!r}")
        return await self._get(
            path_template(
                "/v3/structured-memory/kinds/{kind_name}/versions/{version_num}",
                kind_name=kind_name,
                version_num=version_num,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemoryKindVersion,
        )


class VersionsResourceWithRawResponse:
    def __init__(self, versions: VersionsResource) -> None:
        self._versions = versions

        self.create = to_raw_response_wrapper(
            versions.create,
        )
        self.retrieve = to_raw_response_wrapper(
            versions.retrieve,
        )


class AsyncVersionsResourceWithRawResponse:
    def __init__(self, versions: AsyncVersionsResource) -> None:
        self._versions = versions

        self.create = async_to_raw_response_wrapper(
            versions.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            versions.retrieve,
        )


class VersionsResourceWithStreamingResponse:
    def __init__(self, versions: VersionsResource) -> None:
        self._versions = versions

        self.create = to_streamed_response_wrapper(
            versions.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            versions.retrieve,
        )


class AsyncVersionsResourceWithStreamingResponse:
    def __init__(self, versions: AsyncVersionsResource) -> None:
        self._versions = versions

        self.create = async_to_streamed_response_wrapper(
            versions.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            versions.retrieve,
        )
