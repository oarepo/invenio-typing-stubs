# Written by rpte-stubs. Put changes into stubs.toml, not here. 1c965991ddf8f577
from collections.abc import Callable, Generator
from functools import partial
from typing import Any

from invenio_queues.queue import Queue
from opensearchpy.client import OpenSearch
from werkzeug.local import LocalProxy

def anonymize_user(doc: dict[str, bool | int | str | None]) -> dict[str, bool | int | str | None]: ...
def flag_robots(
    doc: dict[str, bool | str | None], exclude: bool = False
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
    client: LocalProxy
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
    def actionsiter(self) -> Generator[dict[str, Any], None, None]: ...
    def run(self) -> tuple[int, int]: ...
