# Written by rpte-stubs. Put changes into stubs.toml, not here. 34cdf02d5c46d71d
from collections.abc import Callable
from typing import Any

from invenio_records_rest.utils import make_comma_list_a_list as make_comma_list_a_list
from invenio_rest.errors import FieldError as FieldError, RESTValidationError as RESTValidationError
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Bool, Query, Range, Terms
from opensearch_dsl.search import Search
from werkzeug.datastructures.structures import MultiDict as _MultiDict

def nested_filter(field: str, subfield: str) -> Callable[[list[str]], Bool | Terms]: ...
def terms_filter(field: str) -> Callable[[list[str]], Terms]: ...
def range_filter(
    field: str, start_date_math: str | None = None, end_date_math: str | None = None, **kwargs: Any
) -> Callable[[list[str]], Bool | Range]: ...
def _create_filter_dsl(
    urlkwargs: _MultiDict, definitions: dict[str, Callable[[list[str]], Query]]
) -> tuple[list[Terms], _MultiDict]: ...
def _post_filter(
    search: Search, urlkwargs: _MultiDict, definitions: dict[str, Callable[[list[str]], Query]]
) -> tuple[Search, _MultiDict]: ...
def _query_filter(
    search: Search, urlkwargs: _MultiDict, definitions: dict[str, Callable[[list[str]], Query]]
) -> tuple[Search, _MultiDict]: ...
def remove_filter_from_list(
    facet_filters: dict[str, Callable[[list[str]], Query]], facet_names: list[str]
) -> dict[str, Callable[[list[str]], Query]]: ...
def _aggregations(
    search: Search,
    definitions: dict[str, Any],
    updated_filters: dict[str, Callable[[list[str]], Query]] = ...,
    urlkwargs: _MultiDict | None = None,
) -> Search: ...
def default_facets_factory(search: Search, index: str) -> tuple[Search, _MultiDict]: ...
