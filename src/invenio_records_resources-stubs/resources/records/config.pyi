# Written by rpte-stubs. Put changes into stubs.toml, not here. c20b85d22ee917f3
from collections.abc import Mapping

from flask_resources import (
    JSONDeserializer as JSONDeserializer,
    JSONSerializer as JSONSerializer,
    RequestBodyParser as RequestBodyParser,
    ResourceConfig as ResourceConfig,
    ResponseHandler as ResponseHandler,
)
from marshmallow.fields import Field

from .args import SearchRequestArgsSchema as SearchRequestArgsSchema
from .headers import etag_headers as etag_headers

type _Fields = Mapping[str, Field]

class RecordResourceConfig(ResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_read_args: _Fields
    request_view_args: Mapping[str, Field]
    request_search_args: type[SearchRequestArgsSchema]
    request_extra_args: _Fields
    request_headers: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: Mapping[str, ResponseHandler]
    default_accept_mimetype: str
