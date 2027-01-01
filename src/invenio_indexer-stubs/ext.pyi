# Written by rpte-stubs. Put changes into stubs.toml, not here. 9bd2967cad8362be
from collections.abc import Callable

from flask.app import Flask
from invenio_records.api import Record
from werkzeug.utils import cached_property

from . import config as config
from .cli import run as run
from .registry import IndexerRegistry as IndexerRegistry
from .signals import before_record_index as before_record_index

class InvenioIndexer(object):
    registry: IndexerRegistry

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    @cached_property
    def record_to_index(self) -> Callable[[Record], str | tuple[str, str] | None]: ...
