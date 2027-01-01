# Written by rpte-stubs. Put changes into stubs.toml, not here. 317903ca5705ba45
from collections.abc import Mapping

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from marshmallow.fields import Field, String

class PageRequestSearchArgs(SearchRequestArgsSchema):
    sort_direction: String

class PageResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_search_args: type[PageRequestSearchArgs]
    request_view_args: Mapping[str, Field]
    response_handlers: dict[str, ResponseHandler]
