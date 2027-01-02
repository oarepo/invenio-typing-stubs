# Written by rpte-stubs. Put changes into stubs.toml, not here. a37ec3f5f6d64132
from collections.abc import Callable, Mapping
from typing import Any

from flask import Response
from flask_babel.speaklater import LazyString
from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from invenio_i18n import lazy_gettext as _
from invenio_pidstore.errors import (
    PIDAlreadyExists as PIDAlreadyExists,
    PIDDeletedError as PIDDeletedError,
    PIDDoesNotExistError as PIDDoesNotExistError,
    PIDRedirectedError as PIDRedirectedError,
    PIDUnregistered as PIDUnregistered,
)
from invenio_records.systemfields.relations import (
    InvalidCheckValue as InvalidCheckValue,
    InvalidRelationValue as InvalidRelationValue,
)
from invenio_search.engine import search as search
from opensearchpy.exceptions import RequestError

from ..errors import validation_error_to_list_errors as validation_error_to_list_errors
from ..services.errors import (
    ArchiveDownloadTooLargeException as ArchiveDownloadTooLargeException,
    FacetNotFoundError as FacetNotFoundError,
    FailedFileUploadException as FailedFileUploadException,
    FileKeyNotFoundError as FileKeyNotFoundError,
    FilesCountExceededException as FilesCountExceededException,
    PermissionDeniedError as PermissionDeniedError,
    QuerystringValidationError as QuerystringValidationError,
    RecordPermissionDeniedError as RecordPermissionDeniedError,
    RevisionIdMismatchError as RevisionIdMismatchError,
    ValidationErrorGroup as ValidationErrorGroup,
)

class HTTPJSONValidationException(HTTPJSONException):
    description: LazyString

    def __init__(self, exception: ValidationErrorGroup) -> None: ...

class HTTPJSONSearchRequestError(HTTPJSONException):
    causes_responses: dict[str, tuple[int, LazyString]]

    def __init__(self, error: RequestError) -> None: ...

def create_pid_redirected_error_handler() -> Callable[[PIDRedirectedError], Response]: ...

class ErrorHandlersMixin:
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
