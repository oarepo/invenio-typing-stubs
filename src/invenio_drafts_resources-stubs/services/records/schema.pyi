# Written by rpte-stubs. Put changes into stubs.toml, not here. 57b087225677f52a
from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Integer, String
from marshmallow_utils.fields.nestedattr import NestedAttribute as _NestedAttribute

class VersionsSchema(Schema):
    is_latest: Boolean
    is_latest_draft: Boolean
    index: Integer

class ParentSchema(Schema):
    id: String

class RecordSchema(BaseRecordSchema):
    parent: _NestedAttribute
    versions: _NestedAttribute
    is_published: Boolean
    is_draft: Boolean
    expires_at: String
