# Written by rpte-stubs. Put changes into stubs.toml, not here. f95a2716a28c17f7
from collections import OrderedDict
from collections.abc import Callable
from datetime import datetime
from typing import Any

from opensearch_dsl.response import Response
from werkzeug.local import LocalProxy

SUPPORTED_INTERVALS: OrderedDict

def format_range_dt(dt: datetime, interval: str) -> str: ...

class BookmarkAPI(object):
    MAPPINGS: dict[str, dict[str, Any]]
    bookmark_index: str
    client: LocalProxy
    agg_type: str
    agg_interval: str
    new_timestamp: None

    def __init__(self, client: LocalProxy, agg_type: str, agg_interval: str) -> None: ...
    def _ensure_index_exists(func) -> Callable[..., None | datetime | Response]: ...
    def set_bookmark(self, value: str) -> None: ...
    def get_bookmark(self, refresh_time: int = 60) -> datetime | None: ...
    def list_bookmarks(
        self, start_date: datetime | str | None = None, end_date: datetime | str | None = None, limit: int | None = None
    ) -> Response: ...
