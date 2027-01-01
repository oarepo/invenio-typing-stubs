# Written by rpte-stubs. Put changes into stubs.toml, not here. c95c0819a902b75c
from collections.abc import Callable
from typing import Any

from flask_babel.speaklater import LazyString
from flask_resources import HTTPJSONException
from marshmallow.exceptions import ValidationError

class BannerNotExistsError(Exception):
    banner_id: int

    def __init__(self, banner_id: int) -> None: ...
    @property
    def description(self) -> str: ...

class HTTPJSONValidationException(HTTPJSONException):
    description: LazyString

    def __init__(self, exception: ValidationError) -> None: ...

class ErrorHandlersMixin:
    error_handlers: dict[type[Exception], Callable[..., Any]]
