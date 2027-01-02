# Written by rpte-stubs. Put changes into stubs.toml, not here. ab0ba7e45fb04f21
from collections.abc import Mapping
from typing import Any

from _typeshed import Incomplete
from opensearch_dsl.search import QueryProxy

from .function import SF as SF, ScoreFunction as ScoreFunction
from .utils import DslBase as DslBase

type _QueryLike = Mapping[str, Any] | Query | QueryProxy | str

def Q(name_or_query: _QueryLike = "match_all", **params: Any) -> Query: ...

class Query(DslBase):
    _type_name: str
    _type_shortcut: Incomplete
    name: str | None

    def __add__(self, other: Query) -> Query: ...
    def __invert__(self) -> Query: ...
    def __or__(self, other: Query) -> Query: ...
    def __and__(self, other: Query) -> Query: ...

class MatchAll(Query):
    name: str

    def __add__(self, other: Query) -> Query: ...

    __and__ = __rand__ = __radd__ = __add__

    def __or__(self, other: Query) -> Query: ...

    __ror__ = __or__

    def __invert__(self) -> Query: ...

EMPTY_QUERY: MatchAll

class MatchNone(Query):
    name: str

    def __add__(self, other: Query) -> Query: ...

    __and__ = __rand__ = __radd__ = __add__

    def __or__(self, other: Query) -> Query: ...

    __ror__ = __or__

    def __invert__(self) -> Query: ...

class Bool(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

    def __add__(self, other: Query) -> Query: ...

    __radd__ = __add__

    def __or__(self, other: Query) -> Query: ...

    __ror__ = __or__

    @property
    def _min_should_match(self) -> int | str: ...
    def __invert__(self) -> Query: ...
    def __and__(self, other: Query) -> Query: ...

    __rand__ = __and__

class FunctionScore(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

    def __init__(self, **kwargs: Any) -> None: ...

class Boosting(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class ConstantScore(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class DisMax(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Filtered(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Indices(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Percolate(Query):
    name: str

class Nested(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class HasChild(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class HasParent(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class TopChildren(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanFirst(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanMulti(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanNear(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanNot(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanOr(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class FieldMaskingSpan(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class SpanContaining(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

SpanContainining = SpanContaining

class SpanWithin(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Common(Query):
    name: str

class Fuzzy(Query):
    name: str

class FuzzyLikeThis(Query):
    name: str

class FuzzyLikeThisField(Query):
    name: str

class RankFeature(Query):
    name: str

class DistanceFeature(Query):
    name: str

class GeoBoundingBox(Query):
    name: str

class GeoDistance(Query):
    name: str

class GeoDistanceRange(Query):
    name: str

class GeoPolygon(Query):
    name: str

class GeoShape(Query):
    name: str

class GeohashCell(Query):
    name: str

class Ids(Query):
    name: str

class Intervals(Query):
    name: str

class Limit(Query):
    name: str

class Match(Query):
    name: str

class MatchPhrase(Query):
    name: str

class MatchPhrasePrefix(Query):
    name: str

class MatchBoolPrefix(Query):
    name: str

class Exists(Query):
    name: str

class MoreLikeThis(Query):
    name: str

class MoreLikeThisField(Query):
    name: str

class MultiMatch(Query):
    name: str

class Prefix(Query):
    name: str

class QueryString(Query):
    name: str

class Range(Query):
    name: str

class Regexp(Query):
    name: str

class Shape(Query):
    name: str

class SimpleQueryString(Query):
    name: str

class SpanTerm(Query):
    name: str

class Template(Query):
    name: str

class Term(Query):
    name: str

class Terms(Query):
    name: str

class TermsSet(Query):
    name: str

class Wildcard(Query):
    name: str

class Script(Query):
    name: str

class ScriptScore(Query):
    name: str
    _param_defs: Mapping[str, Mapping[str, bool | str]]

class Type(Query):
    name: str

class ParentId(Query):
    name: str

class Wrapper(Query):
    name: str
