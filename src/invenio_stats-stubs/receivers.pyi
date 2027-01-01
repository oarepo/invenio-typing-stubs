# Written by rpte-stubs. Put changes into stubs.toml, not here. cc6bc752e4621f1d
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from invenio_base.utils import obj_or_import_string as obj_or_import_string

from .proxies import current_stats as current_stats

class EventEmitter(object):
    name: str
    builders: list[Callable[..., dict[str, Any] | None]]

    def __init__(self, name: str, builders: list[Callable[..., dict[str, Any] | None]]) -> None: ...
    def __call__(self, *args: Any, **kwargs: Any) -> None: ...

def build_event_emitter(event_name: str, events_config: dict[str, dict[str, Any]] | None = None) -> EventEmitter: ...
def register_receivers(app: Flask, config: dict[str, dict[str, Any]]) -> None: ...

EventEmmiter = EventEmitter
