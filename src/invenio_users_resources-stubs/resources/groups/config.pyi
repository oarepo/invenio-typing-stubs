# Written by rpte-stubs. Put changes into stubs.toml, not here. 94fa6537fdb317ec
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException
from flask_resources.responses import ResponseHandler
from invenio_records_resources.errors import validation_error_to_list_errors as validation_error_to_list_errors
from invenio_records_resources.resources import (
    RecordResource as RecordResource,
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from invenio_records_resources.resources.errors import PermissionDeniedError as PermissionDeniedError
from marshmallow.fields import Field, String
from werkzeug.wrappers.response import Response

from .errors import GroupValidationError as GroupValidationError

class GroupSearchRequestArgsSchema(SearchRequestArgsSchema):
    title: String

def handle_group_validation_error(err: GroupValidationError) -> Response: ...
def handle_group_permission_error(err: PermissionDeniedError) -> Response: ...

class GroupsResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[GroupSearchRequestArgsSchema]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
