# Written by rpte-stubs. Put changes into stubs.toml, not here. edb8f992d2f4de54
from invenio_db import db as db
from invenio_i18n import gettext as _
from invenio_records.models import RecordMetadataBase as RecordMetadataBase
from invenio_records.systemfields.relatedmodelfield import RelatedModelField
from invenio_vocabularies.records.api import Vocabulary
from sqlalchemy.orm.attributes import InstrumentedAttribute

class VocabularyType(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[str]
    pid_type: InstrumentedAttribute[str | None]

    @classmethod
    def create(cls, **data: str) -> VocabularyType: ...
    @classmethod
    def dump_obj(cls, field: RelatedModelField, record: Vocabulary, obj: VocabularyType) -> None: ...
    @classmethod
    def load_obj(cls, field: RelatedModelField, record: Vocabulary) -> VocabularyType | None: ...

class VocabularyMetadata(db.Model, RecordMetadataBase):
    __tablename__: str

class VocabularyScheme(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[str]
    parent_id: InstrumentedAttribute[str]
    name: InstrumentedAttribute[str | None]
    uri: InstrumentedAttribute[str | None]

    @classmethod
    def create(cls, **data: str) -> VocabularyScheme: ...
