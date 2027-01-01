# Written by rpte-stubs. Put changes into stubs.toml, not here. 6aa0861b6a806e0a
from collections.abc import Callable

from _typeshed import Incomplete
from flask.app import Flask
from invenio_records.api import Record

from . import config as config
from .utils import obj_or_import_string as obj_or_import_string

class _RecordUIState:
    app: Flask
    _permission_factory: Callable[[Record], Incomplete] | None
    _export_formats: dict[str, list[tuple[str, dict[str, int | str]]]]

    def __init__(self, app: Flask) -> None: ...
    def export_formats(self, pid_type: str) -> list[tuple[str, dict[str, int | str]]]: ...
    @property
    def permission_factory(self) -> Callable[[Record], Incomplete] | None: ...

class InvenioRecordsUI:
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
