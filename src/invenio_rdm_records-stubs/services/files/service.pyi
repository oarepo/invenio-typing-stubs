# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c02c9760d4efea2
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services.config import (
    RDMFileDraftServiceConfig,
    RDMFileRecordServiceConfig,
    RDMMediaFileDraftServiceConfig,
    RDMMediaFileRecordServiceConfig,
)
from invenio_records_resources.services import FileService
from invenio_records_resources.services.files.results import FileItem

class RDMFileService(FileService):
    config: (  # type: ignore
        RDMFileDraftServiceConfig
        | RDMFileRecordServiceConfig
        | RDMMediaFileDraftServiceConfig
        | RDMMediaFileRecordServiceConfig
    )

    def _check_record_deleted_permissions(self, record: RDMDraft | RDMRecord, identity: Identity) -> None: ...
    def _get_record(
        self, id_: str, identity: Identity, action: str, file_key: str | None = None, **kwargs: Any
    ) -> RDMDraft | RDMRecord: ...
    def commit_file(self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None) -> FileItem: ...
    def delete_file(self, identity: Identity, id_: str, file_key: str, uow: UnitOfWork | None = None) -> FileItem: ...
