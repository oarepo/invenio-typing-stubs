# Written by rpte-stubs. Put changes into stubs.toml, not here. 6ccae84e0b6dfe36
from collections.abc import Mapping

from flask_resources import RequestBodyParser
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from marshmallow.fields import Boolean, Field, String

class BannerServerSearchRequestArgsSchema(SearchRequestArgsSchema):
    sort_direction: String
    active: Boolean
    url_path: String

class BannerResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[BannerServerSearchRequestArgsSchema]
    request_body_parsers: Mapping[str, RequestBodyParser]
    default_content_type: str
    response_handlers: dict[str, ResponseHandler]
