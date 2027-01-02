# Written by rpte-stubs. Put changes into stubs.toml, not here. c8d25e5ebafa12a4
from collections.abc import Callable, Iterator
from functools import partial
from typing import Any

from _typeshed import Incomplete
from invenio_accounts.geolocation import ip2country as ip2country
from invenio_base.utils import obj_or_import_string as obj_or_import_string
from invenio_queues.queue import Queue
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import search as search
from invenio_search.utils import prefix_index as prefix_index
from opensearchpy.client import OpenSearch

from .utils import get_anonymization_salt as get_anonymization_salt

def anonymize_user(doc: dict[str, bool | int | str | None]) -> dict[str, bool | int | str | None]: ...
def flag_robots(
    doc: dict[str, bool | int | str | None], exclude: bool = False
) -> dict[str, bool | int | str | None] | None: ...

filter_robots: partial[dict[str, bool | int | str | None] | None]

def flag_machines(
    doc: dict[str, bool | int | str | None], exclude: bool = False
) -> dict[str, bool | int | str | None]: ...

filter_machines: partial[dict[str, bool | int | str | None]]

def hash_id(iso_timestamp: str, msg: dict[str, bool | int | str | None]) -> str: ...

class EventsIndexer(object):
    default_preprocessors: list[
        Callable[[dict[str, bool | str | None]], dict[str, bool | int | str | None] | None]
        | Callable[[dict[str, bool | int | str | None]], dict[str, bool | int | str | None]]
    ]
    queue: Queue
    client: Incomplete
    index: str
    suffix: str
    preprocessors: list[
        Callable[[dict[str, bool | str | None]], dict[str, bool | int | str | None] | None]
        | Callable[[dict[str, bool | int | str | None]], dict[str, bool | int | str | None] | None]
        | partial[dict[str, bool | int | str | None] | None]
    ]
    double_click_window: int

    def __init__(
        self,
        queue: Queue,
        prefix: str = "events",
        suffix: str = "%Y-%m",
        client: OpenSearch | None = None,
        preprocessors: list[
            Callable[[dict[str, bool | str | None]], dict[str, bool | int | str | None] | None]
            | Callable[[dict[str, bool | int | str | None]], dict[str, bool | int | str | None] | None]
            | partial[dict[str, bool | int | str | None] | None]
        ]
        | None = None,
        double_click_window: int = 10,
    ) -> None: ...
    def actionsiter(self) -> Iterator[dict[str, Any]]: ...
    def run(self) -> tuple[int, int]: ...
