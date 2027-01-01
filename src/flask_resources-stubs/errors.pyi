# Written by rpte-stubs. Put changes into stubs.toml, not here. 6f45a9644a5bec3c
from collections.abc import Callable, Iterable, KeysView
from typing import Any

from _typeshed import Incomplete
from werkzeug.exceptions import HTTPException

from .serializers.json import JSONEncoder as JSONEncoder

def create_error_handler(
    map_func_or_exception: Callable[..., Incomplete] | HTTPJSONException,
) -> Callable[..., Incomplete]: ...

handle_http_exception: Incomplete

class HTTPJSONException(HTTPException):
    errors: list[dict[str, Any]] | None
    code: int

    def __init__(
        self, code: int | None = None, errors: list[dict[str, Any]] | None = None, **kwargs: Incomplete | str | None
    ) -> None: ...
    @property
    def name(self) -> str: ...
    def get_errors(self) -> list[dict[str, Any]] | None: ...
    def get_description(
        self, environ: dict[str, Any] | None = None, scope: Incomplete | None = None
    ) -> Incomplete | str | None: ...
    def get_headers(
        self, environ: dict[str, Any] | None = None, scope: Incomplete | None = None
    ) -> list[tuple[str, str]]: ...
    def get_body(self, environ: dict[str, Any] | None = None, scope: Incomplete | None = None) -> str: ...

class MIMETypeException(HTTPJSONException):
    header_name: str | None
    allowed_mimetypes: KeysView[Incomplete]
    description: str

    def __init__(self, allowed_mimetypes: Iterable[str] | None = None, **kwargs: Incomplete) -> None: ...

class MIMETypeNotAccepted(MIMETypeException):
    code: int
    header_name: str

class InvalidContentType(MIMETypeException):
    code: int
    header_name: str
