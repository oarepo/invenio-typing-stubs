# Written by rpte-stubs. Put changes into stubs.toml, not here. f1eec776fca5580c
from typing import Any

from flask_principal import Identity
from invenio_audit_logs.services.uow import AuditLogOp as AuditLogOp
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.records.api import Draft, Record
from invenio_rdm_records.auditlog.actions import (
    FileCreateAuditLog as FileCreateAuditLog,
    FileDeleteAuditLog as FileDeleteAuditLog,
)
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.config import (
    RDMFileDraftServiceConfig,
    RDMFileRecordServiceConfig,
    RDMMediaFileDraftServiceConfig,
    RDMMediaFileRecordServiceConfig,
)
from invenio_rdm_records.services.errors import RecordDeletedException as RecordDeletedException
from invenio_records_resources.services import FileService as FileService
from invenio_records_resources.services.files.results import FileItem
from invenio_records_resources.services.uow import unit_of_work as unit_of_work

class RDMFileService(FileService):
    config: (  # type: ignore
        RDMFileDraftServiceConfig
        | RDMFileRecordServiceConfig
        | RDMMediaFileDraftServiceConfig
        | RDMMediaFileRecordServiceConfig
    )

    def _check_record_deleted_permissions(self, record: Draft | Record, identity: Identity) -> None: ...
    def _get_record(
        self, id_: str, identity: Identity, action: str, file_key: str | None = None, **kwargs: Any
    ) -> RDMDraft | RDMRecord: ...
    def commit_file(self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None) -> FileItem: ...
    def delete_file(self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None) -> FileItem: ...
