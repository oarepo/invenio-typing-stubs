# Written by rpte-stubs. Put changes into stubs.toml, not here. e1652faf7daca3e4
from collections.abc import Callable
from typing import Any

from flask import Response
from flask_babel.speaklater import LazyString
from flask_resources import HTTPJSONException
from invenio_pidstore.errors import PIDRedirectedError
from opensearchpy.exceptions import RequestError

from ..services.errors import PermissionDeniedError as PermissionDeniedError, ValidationErrorGroup

class HTTPJSONValidationException(HTTPJSONException):
    description: LazyString

    def __init__(self, exception: ValidationErrorGroup) -> None: ...

class HTTPJSONSearchRequestError(HTTPJSONException):
    causes_responses: dict[str, tuple[int, LazyString]]

    def __init__(self, error: RequestError) -> None: ...

def create_pid_redirected_error_handler() -> Callable[[PIDRedirectedError], Response]: ...

class ErrorHandlersMixin:
    error_handlers: dict[type[Exception], Callable[..., Any]]
