# Written by rpte-stubs. Put changes into stubs.toml, not here. d81b163b438f8f84
from collections.abc import Generator
from contextlib import contextmanager

from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMFileRecord, RDMMediaFileRecord, RDMRecord
from invenio_rdm_records.records.processors.base import RecordFilesProcessor
from invenio_records_resources.records.systemfields.files.manager import FilesManager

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
