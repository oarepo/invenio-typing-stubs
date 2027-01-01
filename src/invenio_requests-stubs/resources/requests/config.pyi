# Written by rpte-stubs. Put changes into stubs.toml, not here. 95e4fa67da2e60f6
from collections.abc import Callable, Mapping

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig, SearchRequestArgsSchema
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from marshmallow.fields import Boolean, Field
from werkzeug.wrappers.response import Response

from ...errors import CannotExecuteActionError, NoSuchActionError, RequestLockedError
from .fields import ReferenceString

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
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_search_args: type[RequestSearchRequestArgsSchema]
    error_handlers: FromConfig
    response_handlers: dict[str, ResponseHandler]
