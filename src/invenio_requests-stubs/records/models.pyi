# Written by rpte-stubs. Put changes into stubs.toml, not here. 588e00f90d6aff96
from builtins import type as _type
from datetime import datetime
from uuid import UUID

from invenio_db import db as db
from invenio_files_rest.models import Bucket as Bucket
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from invenio_records_resources.records import FileRecordModelMixin as FileRecordModelMixin
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import Column

class RequestMetadata(db.Model, RecordMetadataBase):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    number: InstrumentedAttribute[str | None]
    expires_at: InstrumentedAttribute[datetime | None]
    bucket_id: InstrumentedAttribute[UUID | None]
    bucket: InstrumentedAttribute[Bucket | None]

class RequestFileMetadata(db.Model, RecordMetadataBase, FileRecordModelMixin):
    __record_model_cls__: _type[RequestMetadata]
    __tablename__: str

class RequestEventModel(db.Model, RecordMetadataBase):
    __tablename__: str
    type: InstrumentedAttribute[str]
    request_id: InstrumentedAttribute[UUID | None]
    request: InstrumentedAttribute[RequestMetadata | None]

class SequenceMixin:
    @declared_attr
    def value(cls) -> Column: ...
    @classmethod
    def next(cls) -> int: ...
    @classmethod
    def max(cls) -> int: ...
    @classmethod
    def _set_sequence(cls, val: int) -> None: ...
    @classmethod
    def insert(cls, val: int) -> None: ...

class RequestNumber(db.Model, SequenceMixin):
    __tablename__: str
