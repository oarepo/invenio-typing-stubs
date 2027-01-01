# Written by rpte-stubs. Put changes into stubs.toml, not here. e08acb7f08b38ade
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources.config import ConfigAttrValue
from marshmallow.fields import Field
from marshmallow.schema import Schema

from .base import RequestParser
from .body import RequestBodyParser

def request_parser(
    schema_or_parser: dict[str, Field] | type[Schema] | RequestParser | ConfigAttrValue,
    location: str | None = None,
    **options: str,
) -> Callable[..., Incomplete]: ...
def request_body_parser(
    parsers: dict[str, Incomplete | RequestBodyParser] | ConfigAttrValue = ...,
    default_content_type: ConfigAttrValue | str = "application/json",
) -> Callable[..., Incomplete]: ...
