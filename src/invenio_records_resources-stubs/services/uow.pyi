# Written by rpte-stubs. Put changes into stubs.toml, not here. 81c24252f9bd4cb8
from collections.abc import Iterator
from typing import Any
from uuid import UUID

from celery.app.task import Task
from celery.local import Proxy
from invenio_db.uow import ModelCommitOp, ModelDeleteOp, Operation, UnitOfWork, unit_of_work
from invenio_indexer.api import RecordIndexer
from invenio_records.api import Record
from invenio_records_resources.records.api import FileRecord, Record as _Record
from opensearch_dsl.index import Index

from ..tasks import send_change_notifications as send_change_notifications

__all__ = ["ModelCommitOp", "ModelDeleteOp", "Operation", "UnitOfWork", "unit_of_work"]

class RecordCommitOp(Operation):
    _record: FileRecord | _Record
    _indexer: RecordIndexer | None
    _index_refresh: bool

    def __init__(self, record: Record, indexer: RecordIndexer | None = None, index_refresh: bool = False) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...
    def on_commit(self, uow: UnitOfWork) -> None: ...

class RecordIndexOp(RecordCommitOp):
    def on_register(self, uow: UnitOfWork) -> None: ...

class RecordBulkIndexOp(Operation):
    _records_iter: Iterator[UUID | str]
    _indexer: RecordIndexer

    def __init__(self, records_iter: Iterator[UUID | str], indexer: RecordIndexer | None = None) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...

class RecordDeleteOp(Operation):
    _record: _Record
    _indexer: RecordIndexer
    _force: bool
    _index_refresh: bool

    def __init__(
        self, record: _Record, indexer: RecordIndexer | None = None, force: bool = False, index_refresh: bool = False
    ) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...
    def on_commit(self, uow: UnitOfWork) -> None: ...

class RecordIndexDeleteOp(RecordDeleteOp):
    def on_register(self, uow: UnitOfWork) -> None: ...

class IndexRefreshOp(Operation):
    _indexer: RecordIndexer
    _index: Index | None
    _kwargs: dict[str, Any]

    def __init__(self, indexer: RecordIndexer, index: Index | None = None, **kwargs: Any) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...

class TaskOp(Operation):
    _celery_task: Task | Proxy
    _args: tuple[str, ...]
    _kwargs: dict[str, Any]
    celery_kwargs: dict[str, int | str]

    def __init__(self, celery_task: Task | Proxy, *args: Any, **kwargs: Any) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
    @classmethod
    def for_async_apply(
        cls,
        celery_task: Task | Proxy,
        args: tuple[str, ...] | None = None,
        kwargs: dict[str, Any] | None = None,
        **celery_kwargs: int | str,
    ) -> TaskOp: ...

class TaskRevokeOp(Operation):
    task_id: str

    def __init__(self, task_id: str) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...

class ChangeNotificationOp(Operation):
    _record_type: str
    _records: list[_Record]

    def __init__(self, record_type: str, records: list[_Record]) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
