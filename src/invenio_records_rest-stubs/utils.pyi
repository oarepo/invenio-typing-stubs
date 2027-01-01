# Written by rpte-stubs. Put changes into stubs.toml, not here. 80a6305264cfcb4d
from collections.abc import Callable
from typing import Any
from uuid import UUID

from flask.app import Flask
from invenio_pidstore.errors import (
    PIDDeletedError as PIDDeletedError,
    PIDDoesNotExistError as PIDDoesNotExistError,
    PIDMissingObjectError as PIDMissingObjectError,
    PIDRedirectedError as PIDRedirectedError,
    PIDUnregistered as PIDUnregistered,
)
from invenio_pidstore.models import PersistentIdentifier
from invenio_pidstore.resolver import Resolver as Resolver
from invenio_records.api import Record as Record
from werkzeug.routing import BaseConverter, PathConverter
from werkzeug.routing.map import Map
from werkzeug.utils import cached_property

from .errors import (
    PIDDeletedRESTError as PIDDeletedRESTError,
    PIDDoesNotExistRESTError as PIDDoesNotExistRESTError,
    PIDMissingObjectRESTError as PIDMissingObjectRESTError,
    PIDRedirectedRESTError as PIDRedirectedRESTError,
    PIDUnregisteredRESTError as PIDUnregisteredRESTError,
)
from .proxies import current_records_rest as current_records_rest

marshmallow_major_version: int

def build_default_endpoint_prefixes(records_rest_endpoints: dict[str, dict[str, Any]]) -> dict[str, str]: ...
def obj_or_import_string(value: Any, default: Any | None = None) -> Any: ...
def load_or_import_from_config(key: str, app: Flask | None = None, default: Any | None = None) -> Any: ...
def allow_all(*args: Any, **kwargs: Any) -> Any: ...
def deny_all(*args: Any, **kwargs: Any) -> Any: ...
def check_search(record: Record, *args: Any, **kwargs: Any) -> Any: ...
def make_comma_list_a_list(elements_to_rocess: list[str]) -> list[str]: ...

class LazyPIDValue(object):
    resolver: Resolver
    value: str

    def __init__(self, resolver: Resolver, value: str) -> None: ...
    @cached_property
    def data(self) -> tuple[PersistentIdentifier, Record]: ...

class PIDConverter(BaseConverter):
    pid_type: str
    getter: Callable[[UUID], dict] | str | None
    record_class: str | None
    object_type: str

    def __init__(
        self,
        url_map: Map,
        pid_type: str,
        getter: Callable[[UUID], dict] | str | None = None,
        record_class: str | None = None,
        object_type: str = "rec",
    ) -> None: ...
    @cached_property
    def resolver(self) -> Resolver: ...
    def to_python(self, value: str) -> LazyPIDValue: ...

class PIDPathConverter(PIDConverter, PathConverter): ...
