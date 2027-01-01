# Written by rpte-stubs. Put changes into stubs.toml, not here. 6c17ed92dec5e6d8
from _io import BytesIO
from dataclasses import dataclass
from io import IOBase
from typing import Any, Optional, Type, Union
from uuid import UUID

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.models import FileInstance
from invenio_files_rest.storage import FileStorage
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.files.transfer.providers.multipart import MultipartTransfer
from invenio_records_resources.services.files.transfer.providers.remote import RemoteTransfer
from sqlalchemy.exc import OperationalError
from urllib3.response import HTTPResponse
from werkzeug.wsgi import LimitedStream

from ...records.models import FileRecordModelMixin
from ..errors import TransferException
from ..uow import Operation
from .transfer.providers.fetch import FetchTransfer
from .transfer.providers.local import LocalTransfer

STAGED_UPLOAD_MARKER: str

class _CleanupUploadOp(Operation):
    file_instance_id: str
    uri: str | None

    def __init__(self, file_instance_id: UUID, uri: str | None) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...

@dataclass(frozen=True)
class _PreparedUpload:
    file_key: str
    record_id: UUID
    file_record_id: UUID
    file_record_model: Type[FileRecordModelMixin]
    object_version_id: UUID
    file_instance_id: UUID
    bucket_id: UUID
    uri: str
    storage: FileStorage
    size_limit: Optional[Union[int, FileSizeLimit]]

    def matches_file_record(self, file_record: FileRecord) -> bool: ...
    def matches_file_instance(self, file_instance: FileInstance) -> bool: ...
    def discard(self) -> None: ...

class UploadConflict(TransferException): ...
class UploadSuperseded(UploadConflict): ...

class FileUpload:
    service: FileService

    def __init__(self, service: FileService) -> None: ...
    def init(
        self,
        transfer: FetchTransfer | LocalTransfer | MultipartTransfer,
        record: Record,
        file_metadata: dict[str, Any],
        uow: UnitOfWork,
    ) -> FileRecord: ...
    def set_content(
        self,
        identity: Identity,
        id_: str,
        record: Record,
        file_key: str,
        stream: HTTPResponse | LimitedStream,
        content_length: int | None,
        uow: UnitOfWork | None = None,
        expected_file_record_id: UUID | None = None,
    ) -> tuple[FileRecord, None]: ...
    def _set_staged_content(
        self,
        identity: Identity,
        id_: str,
        record: Record,
        file_key: str,
        stream: IOBase | BytesIO,
        content_length: int | None,
        *,
        expected_file_record_id: UUID | None = None,
    ) -> tuple[FileRecord, TransferException | None]: ...
    def _set_classic_content(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        record: Record,
        stream: HTTPResponse | LimitedStream,
        content_length: int | None,
        uow: UnitOfWork | None = None,
        expected_file_record_id: UUID | None = None,
    ) -> tuple[FileRecord, None]: ...
    def delete_file(
        self, identity: Identity, id_: str, record: Record, file_key: str, uow: UnitOfWork | None = None
    ) -> FileRecord: ...
    def delete_all_files(
        self, identity: Identity, id_: str, record: Record, uow: UnitOfWork | None = None
    ) -> list[FileRecord]: ...
    def uses_staged_upload(self, file_record: FileRecord) -> bool: ...
    def _supports_staged_upload(self, transfer: FetchTransfer | LocalTransfer | MultipartTransfer) -> bool: ...
    def _supports_staged_contract(self, transfer_cls: type[FetchTransfer | LocalTransfer | RemoteTransfer]) -> bool: ...
    def _set_content_in_uow(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        record: Record,
        stream: HTTPResponse | LimitedStream,
        content_length: int | None,
        *,
        uow: UnitOfWork,
        expected_file_record_id: UUID | None = None,
    ) -> tuple[FileRecord, None]: ...
    def _delete_file_in_uow(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        record: Record,
        uow: UnitOfWork,
        *,
        softdelete_obj: bool = True,
        remove_rf: bool = True,
    ) -> FileRecord: ...
    def _delete_all_files_in_uow(
        self, identity: Identity, id_: str, record: Record, uow: UnitOfWork
    ) -> list[FileRecord]: ...
    def _upload(
        self,
        record: Record,
        file_key: str,
        stream: IOBase | BytesIO,
        content_length: int | None,
        *,
        expected_file_record_id: UUID | None = None,
    ) -> tuple[FileRecord, TransferException | None]: ...
    def _delete_pending_upload(self, identity: Identity, id_: str, record: Record, file_key: str) -> FileRecord: ...
    def _delete_pending_upload_in_uow(
        self, identity: Identity, id_: str, record: Record, file_key: str, uow: UnitOfWork
    ) -> FileRecord: ...
    def _lock_pending_upload(
        self, record: Record, file_record: FileRecord, uow: UnitOfWork
    ) -> tuple[UUID, str | None]: ...
    def _prepare(
        self, record: Record, file_key: str, content_length: int | None, *, expected_file_record_id: UUID | None = None
    ) -> _PreparedUpload: ...
    def _finalize(self, prepared: _PreparedUpload, size: int, checksum: str, retry: bool = True) -> None: ...
    @staticmethod
    def _is_finalized(prepared: _PreparedUpload, size: int, checksum: str) -> bool: ...
    def _abort(self, record: Record, prepared: _PreparedUpload, exception: TransferException) -> FileRecord: ...
    @staticmethod
    def _discard(prepared: _PreparedUpload) -> None: ...
    @staticmethod
    def _schedule_cleanup(prepared: _PreparedUpload) -> None: ...
    @staticmethod
    def _is_connection_lost(error: OperationalError) -> bool: ...
    @staticmethod
    def _size_limit_message(size_limit: int | FileSizeLimit) -> str: ...
