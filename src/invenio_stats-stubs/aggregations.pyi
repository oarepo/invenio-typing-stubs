# Written by rpte-stubs. Put changes into stubs.toml, not here. 5bbb781a57187412
from collections.abc import Callable, Generator
from datetime import datetime
from typing import Any

from dateutil.relativedelta import relativedelta
from opensearch_dsl.response import Response
from opensearch_dsl.search import Search
from werkzeug.local import LocalProxy

from .bookmark import BookmarkAPI

INTERVAL_ROUNDING: dict[str, tuple[str, ...]]
INTERVAL_DELTAS: dict[str, relativedelta]

def filter_robots(query: Search) -> Search: ...

ALLOWED_METRICS: set[str]

class StatAggregator(object):
    name: str
    event: str
    event_index: str
    client: LocalProxy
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
        client: LocalProxy | None = None,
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
    def agg_iter(self, dt: datetime, previous_bookmark: datetime | None) -> Generator[dict[str, Any], None, None]: ...
    def _upper_limit(self, end_date: datetime | None) -> datetime: ...
    def run(
        self, start_date: datetime | None = None, end_date: datetime | None = None, update_bookmark: bool = True
    ) -> list[tuple[int, int]] | None: ...
    def list_bookmarks(
        self, start_date: datetime | str | None = None, end_date: datetime | str | None = None, limit: int | None = None
    ) -> Response: ...
    def delete(self, start_date: datetime | None = None, end_date: datetime | None = None) -> None: ...
