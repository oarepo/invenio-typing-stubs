# Written by rpte-stubs. Put changes into stubs.toml, not here. ff7fd4eeb88984e7
from datetime import timedelta
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_audit_logs.services import AuditLogOp as AuditLogOp
from invenio_db import db as db
from invenio_drafts_resources.auditlog.actions import (
    DraftCreateAuditLog as DraftCreateAuditLog,
    DraftDeleteAuditLog as DraftDeleteAuditLog,
    DraftEditAuditLog as DraftEditAuditLog,
    DraftNewVersionAuditLog as DraftNewVersionAuditLog,
    RecordPublishAuditLog as RecordPublishAuditLog,
)
from invenio_drafts_resources.records.api import Draft, ParentRecord, Record
from invenio_drafts_resources.services.records.config import RecordServiceConfig
from invenio_i18n import gettext as _
from invenio_indexer.api import RecordIndexer
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records_resources.services import (
    LinksTemplate as LinksTemplate,
    RecordService as RecordServiceBase,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.files.results import FileList
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.results import RecordItem, RecordList
from invenio_records_resources.services.uow import (
    RecordBulkIndexOp as RecordBulkIndexOp,
    RecordCommitOp as RecordCommitOp,
    RecordDeleteOp as RecordDeleteOp,
    RecordIndexOp as RecordIndexOp,
    UnitOfWork as UnitOfWork,
    unit_of_work as unit_of_work,
)
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

from ...resources.records.errors import DraftNotCreatedError as DraftNotCreatedError
from .uow import ParentRecordCommitOp as ParentRecordCommitOp

type _JSON = dict[str, Any]

class RecordService(RecordServiceBase):
    _files: FileService | None
    _draft_files: FileService | None
    config: RecordServiceConfig | type[RecordServiceConfig]  # type: ignore

    def __init__(
        self,
        config: RecordServiceConfig,
        files_service: FileService | None = None,
        draft_files_service: FileService | None = None,
    ) -> None: ...
    @property
    def files(self) -> FileService: ...
    @property
    def draft_files(self) -> FileService: ...
    @property
    def schema_parent(self) -> ServiceSchemaWrapper: ...
    @property
    def draft_cls(self) -> type[Draft]: ...
    @property
    def draft_indexer(self) -> RecordIndexer: ...
    def update(self, *args: Any, **kwargs: Any) -> Any: ...
    def search_drafts(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def search_versions(
        self,
        identity: Identity,
        id_: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        permission_action: str = "read",
        **kwargs: Any,
    ) -> RecordList: ...
    def read_draft(self, identity: Identity, id_: str, expand: bool = False) -> RecordItem: ...
    def read_latest(self, identity: Identity, id_: str, expand: bool = False) -> RecordItem: ...
    def update_draft(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> RecordItem: ...
    def create(
        self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RecordItem: ...
    def edit(self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False) -> RecordItem: ...
    def publish(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RecordItem: ...
    def new_version(
        self, identity: Identity, id_: str, uow: UnitOfWork | None = None, expand: bool = False
    ) -> RecordItem: ...
    def delete_draft(
        self, identity: Identity, id_: str, revision_id: int | None = None, uow: UnitOfWork | None = None
    ) -> bool: ...
    def import_files(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> FileList: ...
    def rebuild_index(self, identity: Identity) -> bool: ...
    def validate_draft(self, identity: Identity, id_: str, ignore_field_permissions: bool = False) -> None: ...
    def _validate_draft(self, identity: Identity, draft: Draft, ignore_field_permissions: bool = False) -> None: ...
    def _reindex_latest(
        self,
        latest_id: UUID | None,
        record: Record | None = None,
        draft: Draft | None = None,
        refresh: bool = False,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def _get_record_and_parent_by_id(self, id_: str) -> tuple[Record, ParentRecord]: ...
    def _get_draft_and_parent_by_id(self, id_: str) -> tuple[Draft, ParentRecord]: ...
    def cleanup_drafts(
        self, timedelta: timedelta, uow: UnitOfWork | None = None, search_gc_deletes: int = 60, batch_size: int = 1000
    ) -> None: ...
    def reindex_latest_first(
        self,
        identity: Identity,
        search_preference: str | None = None,
        extra_filter: Query | None = None,
        uow: UnitOfWork | None = None,
    ) -> bool: ...
