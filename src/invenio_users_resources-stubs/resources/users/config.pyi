# Written by rpte-stubs. Put changes into stubs.toml, not here. a1e3db3d816baa85
from collections.abc import Callable, Mapping
from typing import Any

import marshmallow as ma
from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_resources.responses import ResponseHandler
from invenio_cache.errors import LockAcquireFailed as LockAcquireFailed
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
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
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[UsersSearchRequestArgsSchema]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
