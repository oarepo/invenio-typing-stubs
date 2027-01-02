# Written by rpte-stubs. Put changes into stubs.toml, not here. 6754d267942f1669
from datetime import datetime

from invenio_db import db as db
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.relationships import _RelationshipDeclared
from sqlalchemy.sql.schema import Column

class ParentRecordMixin:
    __parent_record_model__: type[RecordMetadataBase] | None

    @declared_attr
    def parent_id(cls) -> Column: ...
    @declared_attr
    def parent(cls) -> _RelationshipDeclared: ...

    index: InstrumentedAttribute[int | None]

class ParentRecordStateMixin:
    __parent_record_model__: type[RecordMetadataBase] | None
    __record_model__: type[RecordMetadataBase] | None
    __draft_model__: type[DraftMetadataBase] | None

    @declared_attr
    def parent_id(cls) -> Column: ...
    @declared_attr
    def latest_id(cls) -> Column: ...

    latest_index: InstrumentedAttribute[int | None]

    @declared_attr
    def next_draft_id(cls) -> Column: ...

class DraftMetadataBase(RecordMetadataBase):
    fork_version_id: InstrumentedAttribute[int | None]
    expires_at: InstrumentedAttribute[datetime | None]
