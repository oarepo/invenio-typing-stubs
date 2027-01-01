# Written by rpte-stubs. Put changes into stubs.toml, not here. a2c0c6e2bc01266d
from io import IOBase
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_i18n import gettext as _
from invenio_records_resources.proxies import current_transfer_registry as current_transfer_registry
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.files.config import FileServiceConfig
from invenio_records_resources.services.files.extractors.zip import ZipFileProxy
from invenio_records_resources.services.files.results import (
    ContainerItemResult,
    ContainerListResult,
    FileItem,
    FileList,
)
from invenio_records_resources.services.files.transfer import TransferStatus as TransferStatus
from werkzeug.wsgi import LimitedStream

from ..base import LinksTemplate as LinksTemplate, Service as Service
from ..errors import (
    ArchiveDownloadTooLargeException as ArchiveDownloadTooLargeException,
    ContainerNotAllowedError as ContainerNotAllowedError,
    FailedFileUploadException as FailedFileUploadException,
    FileKeyNotFoundError as FileKeyNotFoundError,
    NoExtractorFoundError as NoExtractorFoundError,
)
from ..records.schema import ServiceSchemaWrapper as ServiceSchemaWrapper
from ..uow import RecordCommitOp as RecordCommitOp, unit_of_work as unit_of_work
from .schema import InitFileSchemaMixin as InitFileSchemaMixin
from .upload import FileUpload as FileUpload

type _JSON = dict[str, Any]

class FileService(Service):
    _file_schema: ServiceSchemaWrapper
    _initial_file_schema: ServiceSchemaWrapper
    file_upload: FileUpload
    config: FileServiceConfig  # type: ignore

    def __init__(self, config: FileServiceConfig) -> None: ...
    @property
    def record_cls(self) -> type[Record]: ...
    @property
    def file_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def initial_file_schema(self) -> ServiceSchemaWrapper: ...
    def file_result_item(self, *args: Any, **kwargs: Any) -> FileItem: ...
    def file_result_list(self, *args: Any, **kwargs: Any) -> FileList: ...
    def file_result_container_list(self, *args: Any, **kwargs: Any) -> ContainerListResult: ...
    def file_result_container_item(self, *args: Any, **kwargs: Any) -> ContainerItemResult: ...
    def file_links_list_tpl(self, id_: str) -> LinksTemplate: ...
    def container_item_links_list_tpl(self, id_: str, key: str) -> LinksTemplate: ...
    def file_links_item_tpl(self, id_: str | UUID) -> LinksTemplate: ...
    def check_permission(self, identity: Identity, action_name: str, **kwargs: Any) -> bool: ...
    def _get_record(
        self, id_: str, identity: Identity, action: str, file_key: str | None = None, **kwargs: Any
    ) -> Record: ...
    def list_files(self, identity: Identity, id_: str, **kwargs: Any) -> FileList: ...
    def read_archive(self, identity: Identity, id_: str) -> FileList: ...
    def _list_files_result(self, identity: Identity, id_: str, record: Record) -> FileList: ...
    def init_files(
        self, identity: Identity, id_: str, data: list[_JSON], uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileList: ...
    def update_file_metadata(
        self, identity: Identity, id_: str, file_key: str, data: _JSON, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileItem: ...
    def read_file_metadata(self, identity: Identity, id_: str, file_key: str, **kwargs: Any) -> FileItem: ...
    def extract_file_metadata(
        self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileItem: ...
    def commit_file(
        self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileItem: ...
    def delete_file(
        self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileItem: ...
    def delete_all_files(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> FileList: ...
    def set_file_content(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        stream: IOBase,
        content_length: int | None = None,
        uow: UnitOfWork | None = None,
        expected_file_record_id: UUID | None = None,
        **kwargs: Any,
    ) -> FileItem: ...
    def get_file_content(self, identity: Identity, id_: str, file_key: str, **kwargs: Any) -> FileItem: ...
    def get_transfer_metadata(self, identity: Identity, id_: str, file_key: str) -> dict[str, str]: ...
    def update_transfer_metadata(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        transfer_metadata: dict[str, str],
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def set_multipart_file_content(
        self,
        identity: Identity,
        id_: str,
        file_key: str,
        part: int,
        stream: LimitedStream,
        content_length: int | None = None,
        uow: UnitOfWork | None = None,
    ) -> FileItem: ...
    def _check_container_allowed(self, file_key: str) -> None: ...
    def list_container(self, identity: Identity, id_: str, file_key: str) -> ContainerListResult: ...
    def extract_container_item(self, identity: Identity, id_: str, file_key: str, path: str) -> ContainerItemResult: ...
    def open_container_item(self, identity: Identity, id_: str, file_key: str, path: str) -> ZipFileProxy: ...
    def _open_container_item(
        self, identity: Identity, id_: str, file_key: str, path: str
    ) -> tuple[ZipFileProxy, Record, FileRecord]: ...
