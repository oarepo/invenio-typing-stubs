# Written by rpte-stubs. Put changes into stubs.toml, not here. bdcfc00b3ea37a28
from collections.abc import Callable, ItemsView, Mapping
from typing import Any

from _typeshed import Incomplete
from flask.blueprints import Blueprint as _Blueprint

from .config import from_conf as from_conf, resolve_from_conf as resolve_from_conf
from .content_negotiation import with_content_negotiation as with_content_negotiation
from .context import ResourceRequestCtx as ResourceRequestCtx
from .deserializers import JSONDeserializer as JSONDeserializer
from .errors import handle_http_exception as handle_http_exception
from .parsers import RequestBodyParser as RequestBodyParser
from .responses import ResponseHandler as ResponseHandler
from .serializers import JSONSerializer as JSONSerializer

type _JSON = dict[str, Any]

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
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: Mapping[str, ResponseHandler]
    default_accept_mimetype: str

class Resource:
    decorators: list[Callable[..., Incomplete]]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    config: ResourceConfig | type[ResourceConfig]

    def __init__(self, config: ResourceConfig | type[ResourceConfig]) -> None: ...
    def as_blueprint(self, **options: Incomplete) -> _Blueprint: ...
    def create_blueprint(self, **options: str) -> _Blueprint: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def create_error_handlers(self) -> ItemsView[Incomplete, Incomplete]: ...
