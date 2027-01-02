# Written by rpte-stubs. Put changes into stubs.toml, not here. 0e653f36826c8f24
from invenio_records_resources.services.records.schema import BaseRecordSchema as BaseRecordSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Integer, String
from marshmallow_utils.fields import NestedAttribute as NestedAttribute

class VersionsSchema(Schema):
    is_latest: Boolean
    is_latest_draft: Boolean
    index: Integer

class ParentSchema(Schema):
    id: String

class RecordSchema(BaseRecordSchema):
    parent: NestedAttribute
    versions: NestedAttribute
    is_published: Boolean
    is_draft: Boolean
    expires_at: String
