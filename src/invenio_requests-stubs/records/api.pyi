# Written by rpte-stubs. Put changes into stubs.toml, not here. 48ed3cd1723fcc61
from builtins import type as _type
from collections.abc import Generator
from enum import Enum
from functools import partial
from uuid import UUID

from invenio_records.dumpers import SearchDumper
from invenio_records.systemfields import ConstantField, DictField, ModelField
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.records.systemfields import IndexField
from invenio_records_resources.records.systemfields.entity_reference import (
    MultiReferenceEntityField,
    ReferencedEntityField,
)
from invenio_requests.records.systemfields.files import RequestFilesField

from .models import RequestEventModel, RequestFileMetadata, RequestMetadata
from .systemfields import (
    EventTypeField,
    ExpiredStateCalculatedField,
    IdentityField,
    LastActivity,
    LastReply,
    RequestStateCalculatedField,
    RequestStatusField,
    RequestTypeField,
)

class RequestEventFormat(Enum):
    HTML = "html"

class RequestEvent(Record):
    model_cls: _type[RequestEventModel]
    dumper: SearchDumper
    metadata: DictField | None
    schema: ConstantField
    request: ModelField
    request_id: DictField
    type: EventTypeField
    index: IndexField
    id: ModelField
    check_referenced: partial[bool]
    created_by: ReferencedEntityField
    parent_id: DictField

    def pre_commit(self) -> None: ...

def get_files_quota(record: Request | None = None) -> dict[str, int]: ...

class RequestFile(FileRecord):
    model_cls: _type[RequestFileMetadata]

    @classmethod
    def list_by_file_ids(cls, record_id: str, file_ids: list[UUID]) -> Generator[RequestFile, None, None]: ...

class Request(Record):
    event_cls: _type[RequestEvent]
    model_cls: _type[RequestMetadata]
    dumper: SearchDumper
    number: IdentityField
    metadata: None
    index: IndexField
    schema: ConstantField
    type: RequestTypeField
    topic: ReferencedEntityField
    created_by: ReferencedEntityField
    receiver: ReferencedEntityField
    reviewers: MultiReferenceEntityField
    status: RequestStatusField
    is_closed: RequestStateCalculatedField
    is_open: RequestStateCalculatedField
    expires_at: ModelField
    is_expired: ExpiredStateCalculatedField
    last_reply: LastReply
    last_activity_at: LastActivity
    is_locked: DictField
    bucket_id: ModelField
    bucket: ModelField
    files: RequestFilesField
