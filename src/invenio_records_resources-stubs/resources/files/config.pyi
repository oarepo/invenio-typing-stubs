# Written by rpte-stubs. Put changes into stubs.toml, not here. 0639024d8d381311
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import (
    HTTPJSONException as HTTPJSONException,
    ResourceConfig as ResourceConfig,
    create_error_handler as create_error_handler,
)

from ...services.errors import (
    InvalidFileContentError as InvalidFileContentError,
    NoExtractorFoundError as NoExtractorFoundError,
    TransferException as TransferException,
)

class FileResourceConfig(ResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
