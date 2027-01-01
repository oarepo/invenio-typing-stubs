# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c5be619d5c33fef
from typing import Any

from invenio_i18n import gettext as _
from invenio_pidstore.errors import (
    PersistentIdentifierError,
    PIDDeletedError,
    PIDDoesNotExistError,
    PIDMissingObjectError,
    PIDRedirectedError,
)
from invenio_pidstore.models import PersistentIdentifier
from invenio_rest.errors import (
    FieldError as FieldError,
    RESTException as RESTException,
    RESTValidationError as RESTValidationError,
)
from jsonschema.exceptions import ValidationError

class SearchPaginationRESTError(RESTException):
    code: int

    def __init__(self, errors: dict[str, dict[str, list[str]]] | None = None, **kwargs: Any) -> None: ...

class InvalidQueryRESTError(RESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class StyleNotFoundRESTError(RESTException):
    code: int

    def __init__(self, style: str | None = None, **kwargs: Any) -> None: ...

class PIDRESTException(RESTException):
    pid_error: PIDDeletedError | PIDDoesNotExistError | PIDMissingObjectError | PIDRedirectedError

    def __init__(self, pid_error: PersistentIdentifierError | None = None, **kwargs: Any) -> None: ...

class PIDDoesNotExistRESTError(PIDRESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class PIDUnregisteredRESTError(PIDRESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class PIDDeletedRESTError(PIDRESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class PIDMissingObjectRESTError(PIDRESTException):
    code: int

    def __init__(self, pid: PersistentIdentifier, **kwargs: Any) -> None: ...

class PIDRedirectedRESTError(PIDRESTException):
    code: int

    def __init__(self, pid_type: str | None = None, **kwargs: Any) -> None: ...

class PIDResolveRESTError(RESTException):
    code: int

    def __init__(self, pid: PersistentIdentifier | None = None, **kwargs: Any) -> None: ...

class UnsupportedMediaRESTError(RESTException):
    code: int

    def __init__(self, content_type: str | None = None, **kwargs: Any) -> None: ...

class InvalidDataRESTError(RESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class PatchJSONFailureRESTError(RESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class RecordConflictRESTError(RESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...

class SuggestMissingContextRESTError(RESTException):
    code: int

    def __init__(self, ctx_field: str | None = None, **kwargs: Any) -> None: ...

class SuggestNoCompletionsRESTError(RESTException):
    code: int

    def __init__(self, options: str | None = None, **kwargs: Any) -> None: ...

class JSONSchemaValidationError(RESTValidationError):
    code: int

    def __init__(self, error: ValidationError | None = None, **kwargs: Any) -> None: ...

class UnhandledSearchError(RESTException):
    code: int

    def __init__(self, **kwargs: Any) -> None: ...
