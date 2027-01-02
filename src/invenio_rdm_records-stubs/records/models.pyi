# Written by rpte-stubs. Put changes into stubs.toml, not here. eeead017d5b8b727
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from invenio_access.permissions import system_user_id as system_user_id
from invenio_accounts.models import User as User
from invenio_communities.communities.records.models import CommunityMetadata as CommunityMetadata
from invenio_db import db as db
from invenio_drafts_resources.records import (
    DraftMetadataBase as DraftMetadataBase,
    ParentRecordMixin as ParentRecordMixin,
    ParentRecordStateMixin as ParentRecordStateMixin,
)
from invenio_files_rest.models import Bucket as Bucket
from invenio_records.models import RecordMetadataBase as OriginalRecordMetadataBase
from invenio_records_resources.records import FileRecordModelMixin as FileRecordModelMixin
from invenio_requests.records.models import RequestMetadata as RequestMetadata
from sqlalchemy.engine.default import DefaultExecutionContext
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import Column

from ..utils import very_simple_deepcopy as very_simple_deepcopy
from .systemfields.deletion_status import RecordDeletionStatusEnum as RecordDeletionStatusEnum

type _JSON = dict[str, Any]

class RecordMetadataBase(OriginalRecordMetadataBase):
    @classmethod
    def decode(cls, json: _JSON | None) -> _JSON | None: ...
    @classmethod
    def encode(cls, value: _JSON | None) -> _JSON | None: ...

class CommunityRelationMixin:
    __record_model__: type[RDMParentMetadata] | None
    __request_model__: type[RequestMetadata] | None

    @declared_attr
    def community_id(cls) -> Column: ...
    @declared_attr
    def record_id(cls) -> Column: ...
    @declared_attr
    def request_id(cls) -> Column: ...

class RDMParentMetadata(db.Model, RecordMetadataBase):
    __tablename__: str

class RDMParentCommunity(db.Model, CommunityRelationMixin):
    __tablename__: str
    __record_model__: type[RDMParentMetadata]

class RDMRecordMetadata(db.Model, RecordMetadataBase, ParentRecordMixin):
    __tablename__: str
    __parent_record_model__: type[RDMParentMetadata]
    __versioned__: dict[str, Any]
    bucket_id: InstrumentedAttribute[UUID | None]
    bucket: InstrumentedAttribute[Bucket | None]
    media_bucket_id: InstrumentedAttribute[UUID | None]
    media_bucket: InstrumentedAttribute[Bucket | None]
    deletion_status: InstrumentedAttribute[RecordDeletionStatusEnum | str]

class RDMFileRecordMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: type[RDMRecordMetadata]
    __tablename__: str
    __versioned__: dict[str, Incomplete]

class RDMMediaFileRecordMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: type[RDMRecordMetadata]
    __tablename__: str
    __versioned__: dict[str, Any]

class RDMDraftMetadata(db.Model, DraftMetadataBase, ParentRecordMixin):
    __tablename__: str
    __parent_record_model__: type[RDMParentMetadata]
    bucket_id: InstrumentedAttribute[UUID | None]
    bucket: InstrumentedAttribute[Bucket | None]
    media_bucket_id: InstrumentedAttribute[UUID | None]
    media_bucket: InstrumentedAttribute[Bucket | None]

class RDMFileDraftMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: type[RDMDraftMetadata]
    __tablename__: str

class RDMMediaFileDraftMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: type[RDMDraftMetadata]
    __tablename__: str

class RDMVersionsState(db.Model, ParentRecordStateMixin):
    __tablename__: str
    __parent_record_model__: type[RDMParentMetadata]
    __record_model__: type[RDMRecordMetadata]
    __draft_model__: type[RDMDraftMetadata]

def default_max_file_size(context: DefaultExecutionContext) -> int: ...

class RDMRecordQuota(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]

    @declared_attr
    def parent_id(cls) -> Column: ...

    user_id: InstrumentedAttribute[int | None]
    quota_size: InstrumentedAttribute[int]
    max_file_size: InstrumentedAttribute[int]
    notes: InstrumentedAttribute[str]

    @classmethod
    def get_additional_quota_size(
        cls, user_id: int, default_quota: int, exclude_parent_id: UUID | None = None
    ) -> int: ...

class RDMUserQuota(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]

    @declared_attr
    def user_id(cls) -> Column: ...

    quota_size: InstrumentedAttribute[int]
    max_file_size: InstrumentedAttribute[int]
    max_additional_quota_size: InstrumentedAttribute[int | None]
    notes: InstrumentedAttribute[str]

    @classmethod
    def lock_user(cls, user_id: int) -> None: ...
