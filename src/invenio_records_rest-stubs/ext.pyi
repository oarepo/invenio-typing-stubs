# Written by rpte-stubs. Put changes into stubs.toml, not here. f5f63f24bd26983d
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from invenio_records.api import Record
from werkzeug.utils import cached_property

from . import config as config
from .utils import (
    build_default_endpoint_prefixes as build_default_endpoint_prefixes,
    load_or_import_from_config as load_or_import_from_config,
    obj_or_import_string as obj_or_import_string,
)
from .views import create_blueprint as create_blueprint

class _RecordRESTState(object):
    app: Flask

    def __init__(self, app: Flask) -> None: ...
    @cached_property
    def loaders(self) -> dict[str, Callable[[], dict[str, Any] | list[dict[str, Any]] | None]]: ...
    @cached_property
    def read_permission_factory(self) -> Callable[[Record], Incomplete] | None: ...
    @cached_property
    def create_permission_factory(self) -> Callable[[dict[str, Any] | None], Incomplete] | None: ...
    @cached_property
    def update_permission_factory(self) -> Callable[[Record], Incomplete] | None: ...
    @cached_property
    def delete_permission_factory(self) -> Callable[[Record], Incomplete] | None: ...
    @cached_property
    def list_permission_factory(self) -> Callable[[None], Incomplete]: ...
    @cached_property
    def default_endpoint_prefixes(self) -> dict[str, str]: ...
    def reset_permission_factories(self) -> None: ...

class InvenioRecordsREST(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
