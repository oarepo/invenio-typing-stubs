# Written by rpte-stubs. Put changes into stubs.toml, not here. 8dccc38d81f7165a
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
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

from .signals import record_viewed as record_viewed
from .utils import obj_or_import_string as obj_or_import_string

current_permission_factory: Callable[..., Incomplete]

def create_blueprint_from_app(app: Flask) -> _Blueprint: ...
def create_blueprint(endpoints: dict[str, dict[str, str | list[str] | None]]) -> _Blueprint: ...
def create_url_rule(
    endpoint: str,
    route: str | None = None,
    pid_type: str | None = None,
    template: str | None = None,
    permission_factory_imp: str | None = None,
    view_imp: str | None = None,
    record_class: str | None = None,
    methods: list[str] | None = None,
) -> dict[str, Any]: ...
def record_view(
    pid_value: str | None = None,
    resolver: Resolver | None = None,
    template: str | None = None,
    permission_factory: Incomplete | None = None,
    view_method: Callable[[PersistentIdentifier, Record, str | None], Response | str] | None = None,
    **kwargs: Any,
) -> Response | str: ...
def default_view_method(
    pid: PersistentIdentifier, record: Record, template: str | None = None, **kwargs: Any
) -> str: ...
def export(pid: PersistentIdentifier, record: Record, template: str | None = None, **kwargs: Any) -> str: ...
