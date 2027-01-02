# Written by rpte-stubs. Put changes into stubs.toml, not here. 3eed1280b2373c30
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from marshmallow import Schema, post_load, pre_dump, pre_load, validates_schema
from marshmallow.fields import Dict, List, String
from marshmallow_utils.context import context_schema as context_schema
from marshmallow_utils.fields import SanitizedUnicode as SanitizedUnicode

i18n_strings: Dict

class BaseVocabularyRelationSchema(Schema):
    id: String
    administration_schema_type: str

class VocabularyRelationSchema(BaseVocabularyRelationSchema):
    title: Dict

    @pre_load
    def clean(self, data: dict[str, Any] | str, **kwargs: Any) -> dict[str, str] | str: ...

class ContribVocabularyRelationSchema(Schema):
    id: SanitizedUnicode
    ftf_name: str | None
    parent_field_name: str | None
    administration_schema_type: str

    @validates_schema
    def validate_relation_schema(self, data: dict[str, str], **kwargs: Any) -> None: ...

class BaseVocabularySchema(BaseRecordSchema):
    title: Dict
    description: Dict
    icon: String
    tags: List
    administration_schema_type: str

class VocabularySchema(BaseVocabularySchema):
    props: Dict
    type: String

class ModePIDFieldVocabularyMixin:
    @validates_schema
    def validate_id(self, data: dict[str, Any], **kwargs: Any) -> None: ...
    @post_load(pass_many=False)
    def move_id(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @pre_dump(pass_many=False)
    def extract_pid_value(self, data: Record, **kwargs: Any) -> Record: ...

class DatastreamObject(Schema):
    type: String
    args: Dict

class TaskSchema(Schema):
    readers: List
    transformers: List
    writers: List
