# Written by rpte-stubs. Put changes into stubs.toml, not here. 978ee547cb0a780d
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources.responses import ResponseHandler
from invenio_records_resources.resources import RecordResourceConfig
from marshmallow.fields import Field

class RequestFilesResourceConfig(RecordResourceConfig):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]
