# Written by rpte-stubs. Put changes into stubs.toml, not here. 7951b7cb1c72195c
from collections.abc import Generator
from uuid import UUID

from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.records.api import Draft, ParentRecord, Record
from invenio_drafts_resources.services.records.service import RecordService
from invenio_indexer.api import RecordIndexer
from invenio_records_resources.services.uow import RecordCommitOp
from werkzeug.local import LocalProxy

class ParentRecordCommitOp(RecordCommitOp):
    _indexer_context: dict[str, RecordService | LocalProxy] | None
    _record_cls: type[Record]
    _draft_cls: type[Draft]
    _record_indexer: RecordIndexer
    _draft_indexer: RecordIndexer
    _bulk_index: bool

    def __init__(
        self,
        parent: ParentRecord,
        indexer_context: dict[str, RecordService | LocalProxy] | None = None,
        bulk_index: bool = True,
    ) -> None: ...
    def _get_siblings(self) -> tuple[Generator[UUID, None, None], Generator[UUID, None, None]]: ...
    def on_commit(self, uow: UnitOfWork) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
