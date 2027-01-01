# Written by rpte-stubs. Put changes into stubs.toml, not here. 88475f0fba983d40
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import (
    RecordResourceConfig as RecordResourceConfig,
    SearchRequestArgsSchema as SearchRequestArgsSchema,
)
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from marshmallow.fields import Boolean, Field
from werkzeug.wrappers.response import Response

from ...errors import (
    CannotExecuteActionError as CannotExecuteActionError,
    NoSuchActionError as NoSuchActionError,
    RequestLockedError as RequestLockedError,
)
from .fields import ReferenceString as ReferenceString

class RequestSearchRequestArgsSchema(SearchRequestArgsSchema):
    created_by: ReferenceString
    topic: ReferenceString
    receiver: ReferenceString
    is_open: Boolean
    shared_with_me: Boolean

request_error_handlers: dict[
    type[CannotExecuteActionError | NoSuchActionError | RequestLockedError],
    Callable[[CannotExecuteActionError | NoSuchActionError | RequestLockedError], Response],
]

class RequestsResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[RequestSearchRequestArgsSchema]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
