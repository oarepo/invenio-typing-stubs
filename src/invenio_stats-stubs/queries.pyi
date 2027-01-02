# Written by rpte-stubs. Put changes into stubs.toml, not here. 193539e96df2e4cd
from collections.abc import Callable
from datetime import datetime
from typing import Any

from _typeshed import Incomplete
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl
from invenio_search.utils import build_alias_name as build_alias_name
from opensearch_dsl.search import Search
from opensearchpy.client import OpenSearch
from werkzeug.local import LocalProxy

from .errors import InvalidRequestInputError as InvalidRequestInputError
from .utils import format_datetime_iso as format_datetime_iso

class Query(object):
    name: str
    index: str
    client: Incomplete

    def __init__(
        self, name: str, index: str, client: OpenSearch | LocalProxy | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def extract_date(self, date: datetime) -> datetime: ...
    def run(self, *args: Any, **kwargs: Any) -> Any: ...

class DateHistogramQuery(Query):
    allowed_intervals: list[str]
    time_field: str
    copy_fields: dict[str, str]
    query_modifiers: list[Callable[..., Search]]
    required_filters: dict[str, str]
    metric_fields: dict[str, tuple[str, str, dict[str, int]]]
    allowed_metrics: set[str]

    def __init__(
        self,
        time_field: str = "timestamp",
        copy_fields: dict[str, str] | None = None,
        query_modifiers: list[Callable[..., Search]] | None = None,
        required_filters: dict[str, str] | None = None,
        metric_fields: dict[str, tuple[str, str, dict[str, int]]] | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def validate_arguments(self, interval: str, start_date: datetime, end_date: datetime, **kwargs: Any) -> None: ...
    def build_query(self, interval: str, start_date: datetime, end_date: datetime, **kwargs: Any) -> Search: ...
    def process_query_result(
        self, query_result: dict[str, Any], interval: str, start_date: datetime, end_date: datetime
    ) -> dict[str, Any]: ...
    def run(
        self, interval: str = "day", start_date: datetime | None = None, end_date: datetime | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

class TermsQuery(Query):
    time_field: str
    copy_fields: dict[str, str]
    query_modifiers: list[Callable[..., Search]]
    required_filters: dict[str, str]
    aggregated_fields: list[str]
    metric_fields: dict[str, tuple[str, str, dict[str, int]]]
    max_bucket_size: int

    def __init__(
        self,
        time_field: str = "timestamp",
        copy_fields: dict[str, str] | None = None,
        query_modifiers: list[Callable[..., Search]] | None = None,
        required_filters: dict[str, str] | None = None,
        aggregated_fields: list[str] | None = None,
        metric_fields: dict[str, tuple[str, str, dict[str, int]]] | None = None,
        max_bucket_size: int = 10000,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def validate_arguments(self, start_date: datetime | None, end_date: datetime | None, **kwargs: Any) -> None: ...
    def build_query(self, start_date: datetime | None, end_date: datetime | None, **kwargs: Any) -> Search: ...
    def process_query_result(
        self, query_result: dict[str, Any], start_date: datetime | None, end_date: datetime | None
    ) -> dict[str, float | str | None]: ...
    def run(
        self, start_date: datetime | None = None, end_date: datetime | None = None, **kwargs: Any
    ) -> dict[str, float | str | None]: ...

ESQuery = Query
ESDateHistogramQuery = DateHistogramQuery
ESTermsQuery = TermsQuery
