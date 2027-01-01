# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ca952ec473041bc
from typing import Any

from flask_resources.errors import HTTPJSONException as HTTPJSONException
from invenio_i18n import gettext as _
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError

class RedirectException(HTTPJSONException):
    code: int
    location: str

    def __init__(self, location: str, **kwargs: Any) -> None: ...
    def get_headers(
        self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None
    ) -> list[tuple[str, str]]: ...
    def get_body(self, environ: dict[str, Any] | None = None, scope: dict[str, Any] | None = None) -> str: ...

class DraftNotCreatedError(PIDDoesNotExistError): ...
