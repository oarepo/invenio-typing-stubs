# Written by rpte-stubs. Put changes into stubs.toml, not here. 74db43f86e6165b1
from datetime import datetime
from uuid import UUID

from invenio_db import db as db
from invenio_files_rest.models import Bucket as Bucket
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from invenio_records_resources.records import FileRecordModelMixin as FileRecordModelMixin
from sqlalchemy.orm.attributes import InstrumentedAttribute

from .systemfields.deletion_status import CommunityDeletionStatusEnum as CommunityDeletionStatusEnum

class CommunityMetadata(db.Model, RecordMetadataBase):
    __tablename__: str
    slug: InstrumentedAttribute[str | None]
    bucket_id: InstrumentedAttribute[UUID | None]
    bucket: InstrumentedAttribute[Bucket | None]
    deletion_status: InstrumentedAttribute[CommunityDeletionStatusEnum | str]

class CommunityFileMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: type[CommunityMetadata]
    __tablename__: str

class CommunityFeatured(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[int]
    community_id: InstrumentedAttribute[UUID]
    start_date: InstrumentedAttribute[datetime]
