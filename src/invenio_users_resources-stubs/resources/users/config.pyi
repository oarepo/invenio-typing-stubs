# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d4a4ab7228ce1b7
from collections.abc import Callable, Mapping
from typing import Any

import marshmallow as ma
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from invenio_records_resources.services.errors import PermissionDeniedError
from marshmallow.fields import Boolean, Field, List
from werkzeug.wrappers.response import Response

class UsersSearchRequestArgsSchema(SearchRequestArgsSchema):
    is_active: Boolean
    is_blocked: Boolean
    is_verified: Boolean

class UserGroupsActionSchema(ma.Schema):
    groups: List

def handle_user_permission_error(err: PermissionDeniedError) -> Response: ...

class UsersResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[UsersSearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]
