# Written by rpte-stubs. Put changes into stubs.toml, not here. 2856d2d9f5106245
from collections.abc import Callable, Mapping
from re import Pattern
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_search.engine import dsl as dsl
from opensearch_dsl.aggs import DateHistogram, Terms
from opensearch_dsl.query import Bool, Range, Term
from opensearch_dsl.response.aggs import FieldBucket, FieldBucketData
from opensearch_dsl.utils import AttrList
from speaklater import _LazyString

type _Text = str | LazyString

class Facet(dsl.Facet):
    post_filter: bool

    def __init__(self, post_filter: bool | None = None, **kwargs: Any) -> None: ...
    def prepare_aggregation(self, filter_values: list[str]) -> None: ...

class LabelledFacetMixin:
    _label: LazyString | str
    _value_labels: (
        Mapping[Any, LazyString | _LazyString | str]
        | Callable[[list[Any]], Mapping[Any, LazyString | _LazyString | str]]
        | dict[bool | int | str, LazyString]
        | None
    )

    def __init__(
        self,
        label: _Text | None = None,
        value_labels: Mapping[Any, _Text] | Callable[[list[Any]], Mapping[Any, _Text]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def get_value(self, bucket: FieldBucket) -> int | str: ...
    def get_label_mapping(self, buckets: AttrList) -> dict[int | str, LazyString | _LazyString | str]: ...
    def get_values(
        self, data: FieldBucketData, filter_values: list[str]
    ) -> dict[str, list[dict[str, bool | int | str]]]: ...
    def get_labelled_values(self, data: FieldBucketData, filter_values: list[str]) -> dict[str, Any]: ...

class TermsFacet(LabelledFacetMixin, Facet, dsl.TermsFacet): ...

class NestedTermsFacet(TermsFacet):
    _field: str
    _subfield: str
    _splitchar: str

    def __init__(
        self, field: str | None = None, subfield: str | None = None, splitchar: str = "::", **kwargs: Any
    ) -> None: ...
    def get_aggregation(self) -> Terms: ...
    def _parse_values(self, filter_values: list[str]) -> dict[str, list[str]]: ...
    def get_value_filter(self, parsed_value: tuple[str, list[str]]) -> Term: ...
    def add_filter(self, filter_values: list[str]) -> Term: ...
    def get_values(
        self, data: FieldBucketData, filter_values: list[str], key_prefix: str | None = None
    ) -> dict[
        str, list[dict[str, bool | float | int | str | dict[str, list[dict[str, bool | float | int | str]]]]]
    ]: ...
    def get_labelled_values(
        self, data: FieldBucketData, filter_values: list[str], bucket_label: bool = True, key_prefix: str | None = None
    ) -> dict[str, Any]: ...

class CombinedTermsFacet(NestedTermsFacet):
    _field: str
    _combined_field: str
    _parents: Callable[[], list[str]]
    _cached_parents: list[str] | None
    _splitchar: str

    def __init__(
        self, field: str, combined_field: str, parents: Callable[[], list[str]], splitchar: str = "::", **kwargs: Any
    ) -> None: ...
    def get_parents(self) -> list[str]: ...
    def get_aggregation(self) -> Terms: ...
    def get_labelled_values(self, data: FieldBucketData, filter_values: list[str]) -> dict[str, Any]: ...
    def get_value_filter(self, parsed_value: tuple[str, list[str]]) -> Bool | Term: ...

class CFFacetMixin:
    @classmethod
    def field(cls, field: str) -> str: ...

class CFTermsFacet(CFFacetMixin, TermsFacet):
    def __init__(
        self,
        field: str | None = None,
        label: _Text | None = None,
        value_labels: Mapping[Any, _Text] | Callable[[list[Any]], Mapping[Any, _Text]] | None = None,
        **kwargs: Any,
    ) -> None: ...

class CFNestedTermsFacet(CFFacetMixin, NestedTermsFacet):
    def __init__(
        self,
        field: str | None = None,
        label: _Text | None = None,
        value_labels: Mapping[Any, _Text] | Callable[[list[Any]], Mapping[Any, _Text]] | None = None,
        **kwargs: Any,
    ) -> None: ...

class DateFacet(LabelledFacetMixin, Facet):
    _field: str
    _label: LazyString
    _interval: str
    _format: str
    _separator: str
    _active_filter_values: list[str] | None
    _hard_bounds: dict[str, str] | None
    _range_re: Pattern

    def __init__(
        self,
        field: str,
        label: _Text | None = None,
        interval: str = "year",
        format: str = "yyyy",
        separator: str = "..",
        hard_bounds: dict[str, str] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def prepare_aggregation(self, filter_values: list[str]) -> None: ...
    def get_aggregation(self) -> DateHistogram: ...
    def _effective_bounds(self) -> dict[str, str] | None: ...

    _FORMAT_SLICE: dict[str, int]

    def _format_bound(self, normalized_date: str) -> str: ...
    def _resolve_bound(self, value: str, is_start: bool) -> str | None: ...
    def add_filter(self, filter_values: list[str]) -> Range | None: ...
    def _build_range_query(self, value: str) -> Range | None: ...
    def is_filtered(self, key: str, filter_values: list[str]) -> bool: ...
    def _normalize_value(self, value: str) -> dict[str, bool | str | None] | None: ...
    def _normalize_date(self, value: str, is_start: bool) -> str | None: ...
    @staticmethod
    def _last_day_of_month(year: int, month: int) -> int: ...
