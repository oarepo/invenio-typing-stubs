# Written by rpte-stubs. Put changes into stubs.toml, not here. 4e2d8f6227fe9365
from collections.abc import Generator
from contextlib import contextmanager

from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMFileRecord, RDMMediaFileRecord, RDMRecord
from invenio_rdm_records.records.processors.base import RecordFilesProcessor as RecordFilesProcessor
from invenio_rdm_records.services.iiif.storage import tiles_storage as tiles_storage
from invenio_rdm_records.services.iiif.tasks import (
    cleanup_tiles_file as cleanup_tiles_file,
    generate_tiles as generate_tiles,
)
from invenio_records_resources.records.systemfields.files.manager import FilesManager
from invenio_records_resources.services.uow import TaskOp as TaskOp

class TilesProcessor(RecordFilesProcessor):
    @property
    def valid_exts(self) -> list: ...
    def _can_process(self, draft: RDMDraft, record: RDMRecord) -> bool: ...
    def _can_process_file(
        self, file_record: RDMFileRecord | RDMMediaFileRecord, draft: RDMDraft, record: RDMRecord
    ) -> bool: ...
    @contextmanager
    def unlocked_bucket(self, files: FilesManager) -> Generator[None, None, None]: ...
    def _cleanup(self, record: RDMRecord, uow: UnitOfWork | None = None) -> None: ...
    def _process_file(
        self,
        file_record: RDMFileRecord | RDMMediaFileRecord,
        draft: RDMDraft,
        record: RDMRecord,
        file_type: str,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def _process(self, draft: RDMDraft, record: RDMRecord, uow: UnitOfWork) -> None: ...
