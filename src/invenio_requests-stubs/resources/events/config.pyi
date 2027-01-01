# Written by rpte-stubs. Put changes into stubs.toml, not here. 70f5edca8ee97366
from collections.abc import Callable
from typing import Any

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from marshmallow.fields import UUID, String

class RequestCommentsSearchRequestArgsSchema(SearchRequestArgsSchema):
    focus_event_id: UUID

class RequestCommentsResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_list_view_args: dict[str, String]
    request_item_view_args: dict[str, String]
    request_search_args: type[RequestCommentsSearchRequestArgsSchema]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]
