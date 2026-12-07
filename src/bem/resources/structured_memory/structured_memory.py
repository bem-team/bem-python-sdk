# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .buckets import (
    BucketsResource,
    AsyncBucketsResource,
    BucketsResourceWithRawResponse,
    AsyncBucketsResourceWithRawResponse,
    BucketsResourceWithStreamingResponse,
    AsyncBucketsResourceWithStreamingResponse,
)
from .entries import (
    EntriesResource,
    AsyncEntriesResource,
    EntriesResourceWithRawResponse,
    AsyncEntriesResourceWithRawResponse,
    EntriesResourceWithStreamingResponse,
    AsyncEntriesResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from .kinds.kinds import (
    KindsResource,
    AsyncKindsResource,
    KindsResourceWithRawResponse,
    AsyncKindsResourceWithRawResponse,
    KindsResourceWithStreamingResponse,
    AsyncKindsResourceWithStreamingResponse,
)

__all__ = ["StructuredMemoryResource", "AsyncStructuredMemoryResource"]


class StructuredMemoryResource(SyncAPIResource):
    @cached_property
    def buckets(self) -> BucketsResource:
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
        return BucketsResource(self._client)

    @cached_property
    def kinds(self) -> KindsResource:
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
        return KindsResource(self._client)

    @cached_property
    def entries(self) -> EntriesResource:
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
        return EntriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> StructuredMemoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return StructuredMemoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StructuredMemoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return StructuredMemoryResourceWithStreamingResponse(self)


class AsyncStructuredMemoryResource(AsyncAPIResource):
    @cached_property
    def buckets(self) -> AsyncBucketsResource:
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
        return AsyncBucketsResource(self._client)

    @cached_property
    def kinds(self) -> AsyncKindsResource:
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
        return AsyncKindsResource(self._client)

    @cached_property
    def entries(self) -> AsyncEntriesResource:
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
        return AsyncEntriesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncStructuredMemoryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncStructuredMemoryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStructuredMemoryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/bem-team/bem-python-sdk#with_streaming_response
        """
        return AsyncStructuredMemoryResourceWithStreamingResponse(self)


class StructuredMemoryResourceWithRawResponse:
    def __init__(self, structured_memory: StructuredMemoryResource) -> None:
        self._structured_memory = structured_memory

    @cached_property
    def buckets(self) -> BucketsResourceWithRawResponse:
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
        return BucketsResourceWithRawResponse(self._structured_memory.buckets)

    @cached_property
    def kinds(self) -> KindsResourceWithRawResponse:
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
        return KindsResourceWithRawResponse(self._structured_memory.kinds)

    @cached_property
    def entries(self) -> EntriesResourceWithRawResponse:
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
        return EntriesResourceWithRawResponse(self._structured_memory.entries)


class AsyncStructuredMemoryResourceWithRawResponse:
    def __init__(self, structured_memory: AsyncStructuredMemoryResource) -> None:
        self._structured_memory = structured_memory

    @cached_property
    def buckets(self) -> AsyncBucketsResourceWithRawResponse:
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
        return AsyncBucketsResourceWithRawResponse(self._structured_memory.buckets)

    @cached_property
    def kinds(self) -> AsyncKindsResourceWithRawResponse:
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
        return AsyncKindsResourceWithRawResponse(self._structured_memory.kinds)

    @cached_property
    def entries(self) -> AsyncEntriesResourceWithRawResponse:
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
        return AsyncEntriesResourceWithRawResponse(self._structured_memory.entries)


class StructuredMemoryResourceWithStreamingResponse:
    def __init__(self, structured_memory: StructuredMemoryResource) -> None:
        self._structured_memory = structured_memory

    @cached_property
    def buckets(self) -> BucketsResourceWithStreamingResponse:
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
        return BucketsResourceWithStreamingResponse(self._structured_memory.buckets)

    @cached_property
    def kinds(self) -> KindsResourceWithStreamingResponse:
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
        return KindsResourceWithStreamingResponse(self._structured_memory.kinds)

    @cached_property
    def entries(self) -> EntriesResourceWithStreamingResponse:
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
        return EntriesResourceWithStreamingResponse(self._structured_memory.entries)


class AsyncStructuredMemoryResourceWithStreamingResponse:
    def __init__(self, structured_memory: AsyncStructuredMemoryResource) -> None:
        self._structured_memory = structured_memory

    @cached_property
    def buckets(self) -> AsyncBucketsResourceWithStreamingResponse:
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
        return AsyncBucketsResourceWithStreamingResponse(self._structured_memory.buckets)

    @cached_property
    def kinds(self) -> AsyncKindsResourceWithStreamingResponse:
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
        return AsyncKindsResourceWithStreamingResponse(self._structured_memory.kinds)

    @cached_property
    def entries(self) -> AsyncEntriesResourceWithStreamingResponse:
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
        return AsyncEntriesResourceWithStreamingResponse(self._structured_memory.entries)
