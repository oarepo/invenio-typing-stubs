# Written by rpte-stubs. Put changes into stubs.toml, not here. 2713168b177c9cf9
from uuid import UUID

from invenio_db import db as db
from invenio_files_rest.models import Bucket as Bucket
from invenio_records.models import RecordMetadata as RecordMetadata
from sqlalchemy.orm.attributes import InstrumentedAttribute

class RecordsBuckets(db.Model):
    __tablename__: str
    record_id: InstrumentedAttribute[UUID]
    bucket_id: InstrumentedAttribute[UUID]
    bucket: InstrumentedAttribute[Bucket]
    record: InstrumentedAttribute[RecordMetadata]

    @classmethod
    def create(cls, record: RecordMetadata, bucket: Bucket) -> RecordsBuckets: ...
