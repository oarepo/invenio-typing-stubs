# Written by rpte-stubs. Put changes into stubs.toml, not here. 7e7e8ab8a93394ce
from collections.abc import Mapping

from flask_resources import JSONDeserializer as JSONDeserializer, RequestBodyParser as RequestBodyParser
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from marshmallow.fields import Boolean, Field, String

class BannerServerSearchRequestArgsSchema(SearchRequestArgsSchema):
    sort_direction: String
    active: Boolean
    url_path: String

class BannerResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[BannerServerSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: Mapping[str, ResponseHandler]
