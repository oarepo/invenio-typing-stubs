# Written by rpte-stubs. Put changes into stubs.toml, not here. c275074cf68608f5
from typing import Any

from flask_babel.speaklater import LazyString
from flask_resources import HTTPJSONException as _HTTPJSONException
from invenio_rdm_records.services.errors import ValidationErrorWithMessageAsList

class HTTPJSONValidationWithMessageAsListException(_HTTPJSONException):
    description: LazyString

    def __init__(self, exception: ValidationErrorWithMessageAsList) -> None: ...

class HTTPJSONException(_HTTPJSONException):
    _extra_fields: dict[str, dict[str, Any]]

    def __init__(self, code: int | None = None, errors: list[dict[str, Any]] | None = None, **kwargs: Any) -> None: ...
    def get_body(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> str: ...
