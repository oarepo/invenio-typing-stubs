# Written by rpte-stubs. Put changes into stubs.toml, not here. 616a86675c56d661
from typing import Any

from invenio_rest.errors import RESTException as RESTException, RESTValidationError as RESTValidationError

class FilesException(RESTException):
    code: int

class StorageError(FilesException):
    def get_errors(self) -> str | list[dict[str, str]] | None: ...

class UnexpectedFileSizeError(StorageError):
    code: int
    description: str

class InvalidOperationError(FilesException):
    code: int

class MissingQueryParameter(FilesException):
    code: int
    description: str
    arg_name: str

    def __init__(self, arg_name: str, **kwargs: Any) -> None: ...
    def get_description(self, environ: dict[str, Any] | None = None) -> str: ...

class FileInstanceAlreadySetError(InvalidOperationError): ...

class FileInstanceUnreadableError(InvalidOperationError):
    code: int
    description: str

class BucketLockedError(InvalidOperationError):
    code: int
    description: str

class InvalidKeyError(InvalidOperationError):
    code: int
    description: str

class FileSizeError(StorageError):
    code: int

class MultipartException(FilesException): ...

class MultipartAlreadyCompleted(MultipartException):
    code: int
    description: str

class MultipartNotCompleted(MultipartException):
    code: int
    description: str

class MultipartInvalidChunkSize(MultipartException):
    code: int
    description: str

class MultipartInvalidPartNumber(MultipartException):
    code: int
    description: str

class MultipartInvalidSize(MultipartException):
    code: int
    description: str

class MultipartMissingParts(MultipartException):
    code: int
    description: str

class MultipartNoPart(MultipartException):
    code: int
    description: str

class InvalidTagError(InvalidOperationError):
    code: int
    description: str

class DuplicateTagError(InvalidOperationError):
    code: int
    description: str

class ExhaustedStreamError(FilesException):
    code: int

class RESTUnprocessableEntity(RESTValidationError):
    code: int
