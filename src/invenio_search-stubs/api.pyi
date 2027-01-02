# Written by rpte-stubs. Put changes into stubs.toml, not here. d04a3d1b7233bcb9
from collections.abc import Callable, Iterable
from typing import Any, Self
from uuid import UUID

from opensearch_dsl.faceted_search import Facet, FacetedSearch
from opensearch_dsl.query import Query, Terms
from opensearch_dsl.search import ProxyDescriptor
from werkzeug.local import LocalProxy

from .engine import dsl as dsl
from .proxies import current_search_client as current_search_client
from .utils import build_alias_name as build_alias_name

class DefaultFilter(object):
    query_parser: Callable[[Terms], Terms]

    def __init__(
        self, query: Callable[[], Terms] | None = None, query_parser: Callable[[Terms], Terms] | None = None
    ) -> None: ...
    @property
    def query(self) -> Terms: ...
    def __get__(self, obj: object | None, objtype: type[object]) -> Terms: ...

class MinShouldMatch(str):
    def __lt__(self, other: int) -> bool: ...
    def __le__(self, other: int) -> bool: ...
    def __gt__(self, other: int) -> bool: ...
    def __ge__(self, other: int) -> bool: ...

class BaseRecordsSearch(dsl.Search):
    class Meta:
        index: str
        fields: tuple[str]
        facets: dict[str, Facet]
        default_filter: DefaultFilter | Query | list[Query] | None

    query: ProxyDescriptor

    def __init__(self, **kwargs: Any) -> None: ...
    def get_record(self, id_: str | UUID) -> Self: ...
    def get_records(self, ids: Iterable[str | UUID]) -> Self: ...
    @classmethod
    def faceted_search(
        cls,
        query: str | None = None,
        filters: dict[str, list[str] | tuple[str, ...] | str | None] | None = None,
        search: BaseRecordsSearch | None = None,
    ) -> FacetedSearch: ...
    def with_preference_param(self) -> Self: ...
    def _get_user_agent(self) -> bytes: ...
    def _get_user_hash(self) -> str | None: ...

class PrefixedIndexList(list): ...

class PrefixedSearchMixin:
    _original_index: list[str | LocalProxy]

    def prefix_index(self, index: PrefixedIndexList | str | LocalProxy) -> PrefixedIndexList | str: ...
    def _clone(self) -> Self: ...

class BaseRecordsSearchV2(dsl.Search):
    query: ProxyDescriptor

    def __init__(self, fields: tuple[str] = ..., default_filter: Query | None = None, **kwargs: Any) -> None: ...
    def get_record(self, id_: str | UUID) -> Self: ...
    def get_records(self, ids: Iterable[str | UUID]) -> Self: ...
    def with_preference_param(self, preference: str | None = None) -> Self: ...

class RecordsSearch(PrefixedSearchMixin, BaseRecordsSearch):
    _index: PrefixedIndexList | list[str]

    def __init__(self, **kwargs: Any) -> None: ...

class RecordsSearchV2(PrefixedSearchMixin, BaseRecordsSearchV2):
    _index: PrefixedIndexList | list[str] | None

    def __init__(self, **kwargs: Any) -> None: ...

UnPrefixedRecordsSearch = BaseRecordsSearch
UnPrefixedRecordsSearchV2 = BaseRecordsSearchV2
