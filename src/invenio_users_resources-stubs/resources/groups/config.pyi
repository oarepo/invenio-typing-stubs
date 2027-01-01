# Written by rpte-stubs. Put changes into stubs.toml, not here. deccb380b6825c72
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from invenio_records_resources.resources.errors import PermissionDeniedError
from marshmallow.fields import Field, String
from werkzeug.wrappers.response import Response

from .errors import GroupValidationError

class GroupSearchRequestArgsSchema(SearchRequestArgsSchema):
    title: String

def handle_group_validation_error(err: GroupValidationError) -> Response: ...
def handle_group_permission_error(err: PermissionDeniedError) -> Response: ...

class GroupsResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[GroupSearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]
