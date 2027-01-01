# Written by rpte-stubs. Put changes into stubs.toml, not here. 1bdad7452221626b
from collections import namedtuple
from collections.abc import Callable, Iterator
from typing import Any

from flask.app import Flask
from flask_principal import Permission
from invenio_base.utils import (
    load_or_import_from_config as load_or_import_from_config,
    obj_or_import_string as obj_or_import_string,
)
from invenio_queues.proxies import current_queues as current_queues
from invenio_stats.queries import Query
from invenio_stats.receivers import EventEmitter
from kombu.entity import Exchange
from kombu.message import Message
from werkzeug.utils import cached_property

from . import config as config
from .receivers import build_event_emitter as build_event_emitter, register_receivers as register_receivers

_Event = namedtuple("Event", ["name", "queue", "templates", "cls", "params"])
_Aggregation = namedtuple("Aggregation", ["name", "templates", "cls", "params"])
_Query = namedtuple("Query", ["name", "cls", "permission_factory", "params"])

class _InvenioStatsState(object):
    app: Flask
    exchange: Exchange
    _event_emitters: dict[str, EventEmitter]
    _query_objects: dict[str, Query]

    def __init__(self, app: Flask) -> None: ...
    @property
    def events_config(self) -> dict[str, dict[str, Any]]: ...
    @property
    def aggregations_config(self) -> dict[str, dict[str, Any]]: ...
    @property
    def queries_config(self) -> dict[str, dict[str, Any]]: ...
    def get_event_emitter(self, event_name: str) -> EventEmitter: ...
    def get_query(self, query_name: str) -> Query: ...
    @cached_property
    def events(self) -> dict[str, _Event]: ...
    @cached_property
    def aggregations(self) -> dict[str, _Aggregation]: ...
    @cached_property
    def queries(self) -> dict[str, _Query]: ...
    @cached_property
    def permission_factory(self) -> Callable[[str, dict[str, Any]], Permission | None]: ...
    def publish(self, event_type: str, events: list[dict[str, bool | int | str | None]]) -> None: ...
    def consume(
        self, event_type: str, no_ack: bool = True, payload: bool = True
    ) -> Iterator[dict[str, bool | int | str | None] | Message]: ...

class InvenioStats(object):
    _state: _InvenioStatsState

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(self, app: Flask) -> _InvenioStatsState: ...
    def init_config(self, app: Flask) -> None: ...
    def __getattr__(self, name: str) -> Any: ...

def finalize_app(app: Flask) -> None: ...
