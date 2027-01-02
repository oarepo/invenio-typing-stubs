# Written by rpte-stubs. Put changes into stubs.toml, not here. 9ef4c56755e110fb
from collections.abc import Iterator
from typing import Any

from opensearch_dsl.aggs import Agg, Bucket as _Bucket
from opensearch_dsl.search import Search

from ..utils import AttrDict as AttrDict, AttrList as AttrList
from . import AggResponse as AggResponse, Response as Response

type _JSON = dict[str, Any]

class Bucket(AggResponse):
    def __init__(self, aggs: _Bucket, search: Search, data: _JSON, field: Any | None = None) -> None: ...

class FieldBucket(Bucket):
    def __init__(self, aggs: _Bucket, search: Search, data: _JSON, field: Any | None = None) -> None: ...

class BucketData(AggResponse):
    _bucket_class: type[Bucket]

    def _wrap_bucket(self, data: dict[str, Any]) -> FieldBucket: ...
    def __iter__(self) -> Iterator[Any]: ...
    def __len__(self) -> int: ...
    def __getitem__(self, key: int | slice | str) -> Any: ...
    @property
    def buckets(self) -> Any: ...

class FieldBucketData(BucketData):
    _bucket_class: type[FieldBucket]

class TopHitsData(Response):
    def __init__(self, agg: Agg, search: Search, data: _JSON) -> None: ...
