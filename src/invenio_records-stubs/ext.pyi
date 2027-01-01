# Written by rpte-stubs. Put changes into stubs.toml, not here. b5b53f479b8f2d65
from typing import Any

from flask.app import Flask
from invenio_base.utils import obj_or_import_string as obj_or_import_string
from invenio_records.api import Record
from invenio_records.errors import RecordsRefResolverConfigError as RecordsRefResolverConfigError
from invenio_records.resolver import InvenioRefResolver, urljoin_with_custom_scheme as urljoin_with_custom_scheme
from jsonref import JsonRef
from jsonresolver.contrib.jsonref import _JsonLoader
from jsonresolver.core import JSONResolver as _JSONResolver
from werkzeug.local import LocalProxy

from . import config as config
from .validators import _create_validator as _create_validator

class _RecordsState(object):
    app: Flask
    resolver: _JSONResolver
    refresolver_cls: type[InvenioRefResolver]
    refresolver_store: dict[str, dict[str, Any]] | LocalProxy | None
    loader_cls: type[_JsonLoader]

    def __init__(self, app: Flask, entry_point_group: str | None = None) -> None: ...
    def validate(self, data: dict[str, Any], schema: str, **kwargs: Any) -> None: ...
    def replace_refs(self, data: Record) -> dict[str, Any] | JsonRef: ...

class InvenioRecords(object):
    _state: _RecordsState

    def __init__(self, app: Flask | None = None, **kwargs: Any) -> None: ...
    def init_app(
        self, app: Flask, entry_point_group: str = "invenio_records.jsonresolver", **kwargs: Any
    ) -> _RecordsState: ...
    def init_config(self, app: Flask) -> None: ...
