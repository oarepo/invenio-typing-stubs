# Written by rpte-stubs. Put changes into stubs.toml, not here. 663e61bb6ce80296
from collections.abc import Callable

from flask.app import Flask
from invenio_records.api import Record
from werkzeug.utils import cached_property

from .registry import IndexerRegistry

class InvenioIndexer(object):
    registry: IndexerRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    @cached_property
    def record_to_index(self) -> Callable[[Record], str | tuple[str, str] | None]: ...
