# Written by rpte-stubs. Put changes into stubs.toml, not here. d2ea8d1b2e25cb31
from collections.abc import Callable
from typing import Any

from flask.app import Flask

class EventEmitter(object):
    name: str
    builders: list[Callable[..., dict[str, Any] | None]]

    def __init__(self, name: str, builders: list[Callable[..., dict[str, Any] | None]]) -> None: ...
    def __call__(self, *args: Any, **kwargs: Any) -> None: ...

def build_event_emitter(event_name: str, events_config: dict[str, dict[str, Any]] | None = None) -> EventEmitter: ...
def register_receivers(app: Flask, config: dict[str, dict[str, Any]]) -> None: ...

EventEmmiter = EventEmitter
