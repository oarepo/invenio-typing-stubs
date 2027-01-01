# Written by rpte-stubs. Put changes into stubs.toml, not here. ee6ec480927427be
from datetime import datetime
from typing import Any

from werkzeug.exceptions import HTTPException
from werkzeug.wrappers.response import Response

type _JSON = dict[str, Any]

class FieldError(object):
    res: dict[str, str]

    def __init__(self, field: str, message: str, code: int | None = None) -> None: ...
    def to_dict(self) -> _JSON: ...

class RESTException(HTTPException):
    errors: list[FieldError] | None

    def __init__(self, errors: list[FieldError] | None = None, **kwargs: Any) -> None: ...
    def get_errors(self) -> list[dict[str, str]]: ...
    def get_description(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> str: ...
    def get_body(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> str: ...
    def get_headers(
        self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None
    ) -> list[tuple[str, str]]: ...

class InvalidContentType(RESTException):
    code: int
    allowed_content_types: list[str] | tuple[str, ...]
    description: str

    def __init__(self, allowed_content_types: list[str] | tuple[str, ...] | None = None, **kwargs: Any) -> None: ...

class RESTValidationError(RESTException):
    code: int
    description: str

class RESTCSRFError(RESTException):
    code: int
    description: str

class SameContentException(RESTException):
    code: int
    description: str
    etag: str | None
    last_modified: datetime | None

    def __init__(self, etag: str | None, last_modified: datetime | None = None, **kwargs: Any) -> None: ...
    def get_response(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> Response: ...
