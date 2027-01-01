# Written by rpte-stubs. Put changes into stubs.toml, not here. c49986a2b03b96cd
from collections.abc import Callable, Iterator
from datetime import datetime
from typing import Any

from _typeshed import Incomplete
from dateutil.relativedelta import relativedelta
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl, search as search
from invenio_search.utils import prefix_index as prefix_index
from opensearch_dsl.response import Response
from opensearch_dsl.search import Search

from .bookmark import (
    SUPPORTED_INTERVALS as SUPPORTED_INTERVALS,
    BookmarkAPI as BookmarkAPI,
    format_range_dt as format_range_dt,
)
from .utils import get_bucket_size as get_bucket_size

INTERVAL_ROUNDING: dict[str, tuple[str, ...]]
INTERVAL_DELTAS: dict[str, relativedelta]

def filter_robots(query: Search) -> Search: ...

ALLOWED_METRICS: set[str]

class StatAggregator(object):
    name: str
    event: str
    event_index: str
    client: Incomplete
    index: str
    field: str
    metric_fields: dict[str, tuple[str, str, dict[str, int]]]
    interval: str
    doc_id_suffix: str
    index_interval: str
    index_name_suffix: str
    copy_fields: dict[str, str]
    query_modifiers: list[Callable[[Search], Search]]
    bookmark_api: BookmarkAPI
    max_bucket_size: int

    def __init__(
        self,
        name: str,
        event: str,
        client: Incomplete | None = None,
        field: str | None = None,
        metric_fields: dict[str, tuple[str, str, dict[str, int]]] | None = None,
        copy_fields: dict[str, str] | None = None,
        query_modifiers: list[Callable[[Search], Search]] | None = None,
        interval: str = "day",
        index_interval: str = "month",
        max_bucket_size: int = 10000,
    ) -> None: ...
    def _get_oldest_event_timestamp(self) -> datetime: ...
    def _split_date_range(self, lower_limit: datetime, upper_limit: datetime) -> dict[str, datetime]: ...
    def agg_iter(self, dt: datetime, previous_bookmark: datetime | None) -> Iterator[dict[str, Any]]: ...
    def _upper_limit(self, end_date: datetime | None) -> datetime: ...
    def run(
        self, start_date: datetime | None = None, end_date: datetime | None = None, update_bookmark: bool = True
    ) -> list[tuple[int, int]] | None: ...
    def list_bookmarks(
        self, start_date: datetime | str | None = None, end_date: datetime | str | None = None, limit: int | None = None
    ) -> Response: ...
    def delete(self, start_date: datetime | None = None, end_date: datetime | None = None) -> None: ...
