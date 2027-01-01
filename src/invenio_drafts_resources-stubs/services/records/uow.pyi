# Written by rpte-stubs. Put changes into stubs.toml, not here. 3fab77e1a1330bad
from collections.abc import Iterator
from typing import Any
from uuid import UUID

from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.records.api import Draft, ParentRecord, Record
from invenio_drafts_resources.services.records.service import RecordService
from invenio_indexer.api import RecordIndexer
from invenio_records_resources.services.uow import RecordCommitOp as RecordCommitOp
from werkzeug.local import LocalProxy

type _JSON = dict[str, Any]

class ParentRecordCommitOp(RecordCommitOp):
    _indexer_context: dict[str, RecordService | LocalProxy] | None
    _record_cls: type[Record]
    _draft_cls: type[Draft]
    _record_indexer: RecordIndexer
    _draft_indexer: RecordIndexer
    _bulk_index: bool

    def __init__(self, parent: ParentRecord, indexer_context: _JSON | None = None, bulk_index: bool = True) -> None: ...
    def _get_siblings(self) -> tuple[Iterator[UUID], Iterator[UUID]]: ...
    def on_commit(self, uow: UnitOfWork) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
