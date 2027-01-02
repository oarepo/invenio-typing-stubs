# Written by rpte-stubs. Put changes into stubs.toml, not here. 923047765be7637c
from collections.abc import Iterator, Mapping
from typing import Any, Self

from _typeshed import Incomplete
from opensearch_dsl.query import Query
from opensearch_dsl.search import QueryProxy, Search

from .response.aggs import (
    AggResponse as AggResponse,
    BucketData as BucketData,
    FieldBucketData as FieldBucketData,
    TopHitsData as TopHitsData,
)
from .utils import DslBase as DslBase

type _AggLike = Mapping[str, Any] | Agg | str
type _JSON = dict[str, Any]
type _QueryLike = Mapping[str, Any] | Query | QueryProxy | str

def A(name_or_agg: _AggLike, filter: Any = None, **params: Any) -> Agg: ...

class Agg(DslBase):
    _type_name: str
    _type_shortcut: Incomplete
    name: str | None

    def __contains__(self, key: str) -> bool: ...
    def to_dict(self) -> dict[str, dict[str, Any]]: ...
    def result(self, search: Search, data: _JSON) -> AggResponse: ...

class AggBase(object):
    _param_defs: Mapping[str, Mapping[str, bool | str]]

    def __contains__(self, key: str) -> bool: ...
    def __getitem__(self, agg_name: str) -> Any: ...
    def __setitem__(self, agg_name: str, agg: Agg) -> None: ...
    def __iter__(self) -> Iterator[str]: ...
    def _agg(self, bucket: bool, name: str, agg_type: _AggLike, *args: Any, **params: Any) -> Any: ...
    def metric(self, name: str, agg_type: _AggLike, *args: Any, **params: Any) -> Self: ...
    def bucket(self, name: str, agg_type: _AggLike, *args: Any, **params: Any) -> Bucket: ...
    def pipeline(self, name: str, agg_type: _AggLike, *args: Any, **params: Any) -> Self: ...
    def result(self, search: Search, data: _JSON) -> BucketData: ...

class Bucket(AggBase, Agg):
    _base: Any

    def __init__(self, **params: Any) -> None: ...
    def to_dict(self) -> dict[str, dict[str, Any]]: ...

class Filter(Bucket):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

    def __init__(self, filter: _QueryLike | None = None, **params: Any) -> None: ...
    def to_dict(self) -> _JSON: ...

class Pipeline(Agg): ...

class Filters(Bucket):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Children(Bucket):
    name: str

class Parent(Bucket):
    name: str

class DateHistogram(Bucket):
    name: str

    def result(self, search: Search, data: _JSON) -> FieldBucketData: ...

class AutoDateHistogram(DateHistogram):
    name: str

class DateRange(Bucket):
    name: str

class GeoDistance(Bucket):
    name: str

class GeohashGrid(Bucket):
    name: str

class GeotileGrid(Bucket):
    name: str

class GeoCentroid(Bucket):
    name: str

class Global(Bucket):
    name: str

class Histogram(Bucket):
    name: str

    def result(self, search: Search, data: _JSON) -> FieldBucketData: ...

class IPRange(Bucket):
    name: str

class Missing(Bucket):
    name: str

class Nested(Bucket):
    name: str

class Range(Bucket):
    name: str

class RareTerms(Bucket):
    name: str

    def result(self, search: Search, data: _JSON) -> FieldBucketData: ...

class ReverseNested(Bucket):
    name: str

class SignificantTerms(Bucket):
    name: str

class SignificantText(Bucket):
    name: str

class Terms(Bucket):
    name: str

    def result(self, search: Search, data: _JSON) -> FieldBucketData: ...

class Sampler(Bucket):
    name: str

class DiversifiedSampler(Bucket):
    name: str

class Composite(Bucket):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class VariableWidthHistogram(Bucket):
    name: str

    def result(self, search: Search, data: _JSON) -> FieldBucketData: ...

class TopHits(Agg):
    name: str

    def result(self, search: Search, data: _JSON) -> TopHitsData: ...

class Avg(Agg):
    name: str

class WeightedAvg(Agg):
    name: str

class Cardinality(Agg):
    name: str

class ExtendedStats(Agg):
    name: str

class Boxplot(Agg):
    name: str

class GeoBounds(Agg):
    name: str

class Max(Agg):
    name: str

class MedianAbsoluteDeviation(Agg):
    name: str

class Min(Agg):
    name: str

class Percentiles(Agg):
    name: str

class PercentileRanks(Agg):
    name: str

class ScriptedMetric(Agg):
    name: str

class Stats(Agg):
    name: str

class Sum(Agg):
    name: str

class TTest(Agg):
    name: str

class ValueCount(Agg):
    name: str

class AvgBucket(Pipeline):
    name: str

class BucketScript(Pipeline):
    name: str

class BucketSelector(Pipeline):
    name: str

class CumulativeSum(Pipeline):
    name: str

class CumulativeCardinality(Pipeline):
    name: str

class Derivative(Pipeline):
    name: str

class ExtendedStatsBucket(Pipeline):
    name: str

class Inference(Pipeline):
    name: str

class MaxBucket(Pipeline):
    name: str

class MinBucket(Pipeline):
    name: str

class MovingFn(Pipeline):
    name: str

class MovingAvg(Pipeline):
    name: str

class MovingPercentiles(Pipeline):
    name: str

class Normalize(Pipeline):
    name: str

class PercentilesBucket(Pipeline):
    name: str

class SerialDiff(Pipeline):
    name: str

class StatsBucket(Pipeline):
    name: str

class SumBucket(Pipeline):
    name: str

class BucketSort(Pipeline):
    name: str
