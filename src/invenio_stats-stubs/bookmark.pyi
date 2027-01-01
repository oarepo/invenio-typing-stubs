# Written by rpte-stubs. Put changes into stubs.toml, not here. 21f80b17755ac04a
from collections import OrderedDict
from collections.abc import Callable
from datetime import datetime
from typing import Any

from _typeshed import Incomplete
from invenio_search.engine import dsl as dsl, search as search
from invenio_search.utils import prefix_index as prefix_index
from opensearch_dsl.response import Response
from opensearchpy import OpenSearch
from werkzeug.local import LocalProxy

from .utils import format_datetime_iso as format_datetime_iso

SUPPORTED_INTERVALS: OrderedDict

def format_range_dt(dt: datetime, interval: str) -> str: ...

class BookmarkAPI(object):
    MAPPINGS: dict[str, dict[str, Any]]
    bookmark_index: str
    client: Incomplete
    agg_type: str
    agg_interval: str
    new_timestamp: None

    def __init__(self, client: OpenSearch | LocalProxy[OpenSearch], agg_type: str, agg_interval: str) -> None: ...
    def _ensure_index_exists(func) -> Callable[..., None | datetime | Response]: ...
    def set_bookmark(self, value: str) -> None: ...
    def get_bookmark(self, refresh_time: int = 60) -> datetime | None: ...
    def list_bookmarks(
        self, start_date: datetime | str | None = None, end_date: datetime | str | None = None, limit: int | None = None
    ) -> Response: ...
