# Written by rpte-stubs. Put changes into stubs.toml, not here. 2dcf5c16deb1a183
from typing import Any

from marshmallow.exceptions import ValidationError
from werkzeug.exceptions import HTTPException

class OAuth2ServerError(Exception): ...

class ScopeDoesNotExists(OAuth2ServerError):
    scope: str

    def __init__(self, scope: str, *args: Any, **kwargs: Any) -> None: ...

class JWTExtendedException(HTTPException):
    errors: list[ValidationError] | None

    def __init__(self, errors: list[ValidationError] | None = None, **kwargs: Any) -> None: ...
    def get_errors(self) -> list[dict[str, Any]] | None: ...
    def get_body(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> str: ...
    def get_headers(
        self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None
    ) -> list[tuple[str, str]]: ...

class JWTDecodeError(JWTExtendedException):
    code: int
    description: str

class JWTInvalidIssuer(JWTExtendedException):
    code: int
    description: str

class JWTExpiredToken(JWTExtendedException):
    code: int
    description: str

class JWTInvalidHeaderError(JWTExtendedException):
    code: int
    description: str

class JWTNoAuthorizationError(JWTExtendedException):
    code: int
    description: str
