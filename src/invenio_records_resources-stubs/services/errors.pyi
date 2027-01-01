# Written by rpte-stubs. Put changes into stubs.toml, not here. 22ae9b6a3597947f
from typing import Any

from flask_principal import PermissionDenied as PermissionDenied
from invenio_i18n import gettext as _
from invenio_pidstore.models import PersistentIdentifier
from invenio_records_resources.records.api import FileRecord, PersistentIdentifierWrapper, Record
from marshmallow import ValidationError

class RecordPermissionDeniedError(PermissionDenied):
    description: str
    record: Record
    action_name: str

    def __init__(
        self, action_name: str | None = None, record: Record | None = None, *args: Any, **kwargs: Any
    ) -> None: ...

class PermissionDeniedError(PermissionDenied):
    @property
    def description(self) -> str: ...

class RevisionIdMismatchError(Exception):
    record_revision_id: int
    expected_revision_id: int

    def __init__(self, record_revision_id: int, expected_revision_id: int) -> None: ...
    @property
    def description(self) -> str: ...

class QuerystringValidationError(ValidationError): ...

class ValidationErrorGroup(Exception):
    errors: list[dict[str, Any]]

    def __init__(self, errors: list[dict[str, Any]]) -> None: ...

class TransferException(Exception): ...

class ArchiveDownloadTooLargeException(Exception):
    max_size: int

    def __init__(self, max_size: int) -> None: ...

class FacetNotFoundError(Exception):
    vocabulary_id: str

    def __init__(self, vocabulary_id: str) -> None: ...

class FileKeyNotFoundError(Exception):
    recid: str
    file_key: str

    def __init__(self, recid: str, file_key: str) -> None: ...

class FailedFileUploadException(Exception):
    recid: PersistentIdentifier | PersistentIdentifierWrapper
    file_key: str
    file: FileRecord

    def __init__(
        self, recid: PersistentIdentifier | PersistentIdentifierWrapper, file: FileRecord, file_key: str
    ) -> None: ...

class FilesCountExceededException(Exception):
    def __init__(self, max_files: int, resulting_files_count: int) -> None: ...

class NoExtractorFoundError(Exception):
    file_key: str

    def __init__(self, file_key: str) -> None: ...

class ContainerNotAllowedError(Exception):
    file_key: str

    def __init__(self, file_key: str) -> None: ...

class InvalidFileContentError(Exception):
    file_key: str
    msg: str

    def __init__(self, file_key: str, msg: str) -> None: ...

class InvalidZipException(ValueError): ...
