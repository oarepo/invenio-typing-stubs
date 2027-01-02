# Written by rpte-stubs. Put changes into stubs.toml, not here. 0f6b50ef23522c4c
from collections.abc import Callable, Mapping
from typing import Any

from flask_babel.speaklater import LazyString
from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.errors import validation_error_to_list_errors as validation_error_to_list_errors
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
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
