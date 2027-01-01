# Written by rpte-stubs. Put changes into stubs.toml, not here. e76eb8a1855c719c
from invenio_db import db as db
from invenio_files_rest.models import ObjectVersion as ObjectVersion
from invenio_records.models import RecordMetadataBase
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.relationships import _RelationshipDeclared
from sqlalchemy.sql.schema import Column, Index

class FileRecordModelMixin:
    __record_model_cls__: type[RecordMetadataBase] | None
    key: InstrumentedAttribute[str]

    @declared_attr
    def record_id(cls) -> Column: ...
    @declared_attr
    def record(cls) -> _RelationshipDeclared: ...
    @declared_attr
    def object_version_id(cls) -> Column: ...
    @declared_attr
    def object_version(cls) -> _RelationshipDeclared: ...
    @declared_attr
    def __table_args__(cls) -> tuple[Index]: ...
