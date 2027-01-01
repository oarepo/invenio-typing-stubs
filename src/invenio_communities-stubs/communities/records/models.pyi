# Written by rpte-stubs. Put changes into stubs.toml, not here. 310f97eff5772115
from datetime import datetime
from uuid import UUID

from invenio_db import db
from invenio_files_rest.models import Bucket
from invenio_records.models import RecordMetadataBase
from invenio_records_resources.records import FileRecordModelMixin
from sqlalchemy.orm.attributes import InstrumentedAttribute

from .systemfields.deletion_status import CommunityDeletionStatusEnum

class CommunityMetadata(db.Model, RecordMetadataBase):
    __tablename__: str
    slug: InstrumentedAttribute[str]
    bucket_id: InstrumentedAttribute[UUID]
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
