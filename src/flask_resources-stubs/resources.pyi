# Written by rpte-stubs. Put changes into stubs.toml, not here. 0733f06c3ab46007
from collections.abc import Callable, ItemsView, Mapping
from typing import Any

from _typeshed import Incomplete
from flask.blueprints import Blueprint as _Blueprint

from .parsers import RequestBodyParser
from .responses import ResponseHandler

def route(
    method: str,
    rule: str,
    view_meth: Callable[..., Incomplete],
    endpoint: str | None = None,
    rule_options: Incomplete | None = None,
    apply_decorators: bool = True,
) -> dict[str, Any]: ...

class ResourceConfig:
    blueprint_name: str | None
    url_prefix: str | None
    error_handlers: dict[Incomplete, Incomplete]
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: dict[str, ResponseHandler]
    default_accept_mimetype: str

class Resource:
    decorators: list[Callable[..., Incomplete]]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    config: ResourceConfig | type[ResourceConfig]

    def __init__(self, config: ResourceConfig | type[ResourceConfig]) -> None: ...
    def as_blueprint(self, **options: Incomplete) -> _Blueprint: ...
    def create_blueprint(self, **options: str) -> _Blueprint: ...
    def create_url_rules(self) -> list[Incomplete]: ...
    def create_error_handlers(self) -> ItemsView[Incomplete, Incomplete]: ...
