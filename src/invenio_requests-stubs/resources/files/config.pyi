# Written by rpte-stubs. Put changes into stubs.toml, not here. 58e0ed70dd8a52fd
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfig
from invenio_requests.services.files.errors import (
    RequestFileNotFoundError as RequestFileNotFoundError,
    RequestFileSizeLimitError as RequestFileSizeLimitError,
)
from marshmallow.fields import Field

class RequestFilesResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
