# Written by rpte-stubs. Put changes into stubs.toml, not here. e77e58a6bf53141c
from builtins import type as _type
from collections.abc import Iterator
from enum import Enum
from functools import partial
from uuid import UUID

from invenio_db import db as db
from invenio_files_rest.models import ObjectVersion as ObjectVersion
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.systemfields import (
    ConstantField as ConstantField,
    DictField as DictField,
    ModelField as ModelField,
)
from invenio_records_resources.records.api import FileRecord as FileRecord, Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField
from invenio_records_resources.records.systemfields.entity_reference import (
    MultiReferenceEntityField,
    ReferencedEntityField,
)
from invenio_requests.records.systemfields.files import RequestFilesField as RequestFilesField

from ..customizations import RequestState as State
from .dumpers import (
    CalculatedFieldDumperExt as CalculatedFieldDumperExt,
    GrantTokensDumperExt as GrantTokensDumperExt,
    ParentChildDumperExt as ParentChildDumperExt,
)
from .models import (
    RequestEventModel as RequestEventModel,
    RequestFileMetadata as RequestFileMetadata,
    RequestMetadata as RequestMetadata,
)
from .systemfields import (
    EntityReferenceField as EntityReferenceField,
    EventTypeField as EventTypeField,
    ExpiredStateCalculatedField as ExpiredStateCalculatedField,
    IdentityField as IdentityField,
    LastActivity as LastActivity,
    LastReply as LastReply,
    RequestStateCalculatedField as RequestStateCalculatedField,
    RequestStatusField as RequestStatusField,
    RequestTypeField as RequestTypeField,
)
from .systemfields.entity_reference import (
    MultiEntityReferenceField as MultiEntityReferenceField,
    check_allowed_creators as check_allowed_creators,
    check_allowed_receivers as check_allowed_receivers,
    check_allowed_references as check_allowed_references,
    check_allowed_reviewers as check_allowed_reviewers,
    check_allowed_topics as check_allowed_topics,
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
    def list_by_file_ids(cls, record_id: str, file_ids: list[UUID]) -> Iterator[RequestFile]: ...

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
