# Written by rpte-stubs. Put changes into stubs.toml, not here. fd802f2e40c8e32e
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from invenio_base.utils import entry_points as entry_points
from kombu.connection import ConnectionPool
from werkzeug.utils import cached_property

from . import config as config
from .errors import DuplicateQueueError as DuplicateQueueError
from .queue import Queue as Queue

class _InvenioQueuesState(object):
    app: Flask
    _queues: dict[str, Queue] | None
    connection_pool: Callable[[], ConnectionPool]
    entry_point_group: str

    def __init__(self, app: Flask, connection_pool: Callable[[], ConnectionPool], entry_point_group: str) -> None: ...
    @cached_property
    def queues(self) -> dict[str, Queue]: ...
    def _action(self, action: str, queues: tuple[str, ...] | None = None) -> None: ...
    def declare(self, **kwargs: Any) -> None: ...
    def delete(self, **kwargs: Any) -> None: ...
    def purge(self, force: bool = False, **kwargs: Any) -> None: ...

class InvenioQueues(object):
    _state: _InvenioQueuesState

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    def init_app(self, app: Flask, entry_point_group: str = "invenio_queues.queues") -> Flask: ...
    def init_config(self, app: Flask) -> None: ...
