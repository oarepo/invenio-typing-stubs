# Written by rpte-stubs. Put changes into stubs.toml, not here. a1d99074e97ff666
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources.config import ConfigAttrValue
from flask_resources.deserializers.json import JSONDeserializer as JSONDeserializer
from marshmallow.fields import Field
from marshmallow.schema import Schema

from ..config import resolve_from_conf as resolve_from_conf
from ..context import resource_requestctx as resource_requestctx
from ..errors import InvalidContentType as InvalidContentType
from .base import RequestParser as RequestParser
from .body import RequestBodyParser as RequestBodyParser

def request_parser(
    schema_or_parser: dict[str, Field] | type[Schema] | RequestParser | ConfigAttrValue,
    location: str | None = None,
    **options: str,
) -> Callable[..., Incomplete]: ...
def request_body_parser(
    parsers: dict[str, Incomplete | RequestBodyParser] | ConfigAttrValue = ...,
    default_content_type: ConfigAttrValue | str = "application/json",
) -> Callable[..., Incomplete]: ...
