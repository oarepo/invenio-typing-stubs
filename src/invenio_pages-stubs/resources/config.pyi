# Written by rpte-stubs. Put changes into stubs.toml, not here. e1046269d5128c4f
from collections.abc import Mapping

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from marshmallow.fields import Field, String

class PageRequestSearchArgs(SearchRequestArgsSchema):
    sort_direction: String

class PageResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_search_args: type[PageRequestSearchArgs]
    request_view_args: Mapping[str, Field]
    response_handlers: Mapping[str, ResponseHandler]
