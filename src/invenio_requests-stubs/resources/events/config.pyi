# Written by rpte-stubs. Put changes into stubs.toml, not here. 100d5d2829bb5706
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from marshmallow.fields import UUID, String

from ...errors import (
    ChildrenNotSupportedError as ChildrenNotSupportedError,
    NestedChildrenNotAllowedError as NestedChildrenNotAllowedError,
    RequestEventPermissionError as RequestEventPermissionError,
    RequestLockedError as RequestLockedError,
)

class RequestCommentsSearchRequestArgsSchema(SearchRequestArgsSchema):
    focus_event_id: UUID

class RequestCommentsResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_list_view_args: dict[str, String]
    request_item_view_args: dict[str, String]
    request_search_args: type[RequestCommentsSearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
