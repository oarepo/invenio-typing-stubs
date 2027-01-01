# Written by rpte-stubs. Put changes into stubs.toml, not here. 09a02a7442982723
from collections.abc import Mapping

from flask_resources import RequestBodyParser, ResourceConfig, ResponseHandler
from marshmallow.fields import Field

from .args import SearchRequestArgsSchema

type _Fields = Mapping[str, Field]

class RecordResourceConfig(ResourceConfig):
    blueprint_name: str | None
    url_prefix: str
    routes: dict[str, str]
    request_read_args: _Fields
    request_view_args: Mapping[str, Field]
    request_search_args: type[SearchRequestArgsSchema]
    request_extra_args: _Fields
    request_headers: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: dict[str, ResponseHandler]
    default_accept_mimetype: str
