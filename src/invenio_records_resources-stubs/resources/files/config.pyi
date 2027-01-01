# Written by rpte-stubs. Put changes into stubs.toml, not here. f3041317476a9321
from collections.abc import Callable
from typing import Any

from flask_resources import ResourceConfig

class FileResourceConfig(ResourceConfig):
    blueprint_name: str | None
    url_prefix: str
    routes: dict[str, str]
    error_handlers: dict[type[Exception], Callable[..., Any]]
