# Written by rpte-stubs. Put changes into stubs.toml, not here. 010cd9b03f1edf7d
from collections.abc import Generator
from datetime import timedelta
from typing import Literal, Self, overload
from uuid import UUID

from invenio_db import db as db
from invenio_drafts_resources.records.models import ParentRecordStateMixin
from invenio_pidstore.models import PIDStatus as PIDStatus
from invenio_pidstore.providers.recordid_v2 import RecordIdProviderV2 as RecordIdProviderV2
from invenio_records.models import RecordMetadataBase
from invenio_records.systemfields import ModelField as ModelField
from invenio_records_resources.records import Record as RecordBase
from invenio_records_resources.records.systemfields import (
    PIDField as PIDField,
    PIDStatusCheckField as PIDStatusCheckField,
)

from .systemfields import ParentField as ParentField, VersionsField as VersionsField

class DraftRecordIdProviderV2(RecordIdProviderV2):
    default_status_with_obj: PIDStatus

class ParentRecord(RecordBase):
    model_cls: type[RecordMetadataBase] | None
    pid: PIDField

class Record(RecordBase):
    is_draft: bool
    model_cls: type[RecordMetadataBase] | None
    versions_model_cls: type[ParentRecordStateMixin]
    parent_record_cls: type[ParentRecord]
    pid: PIDField
    is_published: PIDStatusCheckField
    parent: ParentField
    versions: VersionsField

    @overload
    @classmethod
    def get_records_by_parent(
        cls, parent: ParentRecord, with_deleted: bool = True, *, ids_only: Literal[True]
    ) -> Generator[UUID, None, None]: ...
    @overload
    @classmethod
    def get_records_by_parent(
        cls, parent: ParentRecord, with_deleted: bool = True, ids_only: Literal[False] = False
    ) -> Generator[Self, None, None]: ...
    @classmethod
    def get_latest_by_parent(cls, parent: ParentRecord, id_only: bool = False) -> Self | UUID | None: ...
    @classmethod
    def publish(cls, draft: Draft) -> Self: ...
    def register(self) -> None: ...

class Draft(Record):
    is_draft: bool
    model_cls: type[RecordMetadataBase] | None
    versions_model_cls: type[ParentRecordStateMixin]
    parent_record_cls: type[ParentRecord]
    pid: PIDField
    parent: ParentField
    versions: VersionsField
    expires_at: ModelField
    fork_version_id: ModelField

    @classmethod
    def new_version(cls, record: Record) -> Self: ...
    @classmethod
    def edit(cls, record: Record) -> Self: ...
    @classmethod
    def cleanup_drafts(cls, td: timedelta, search_gc_deletes: int = 60, max_drafts: int = 1000) -> int: ...
