# Written by rpte-stubs. Put changes into stubs.toml, not here. 82290d4a1f16f455
from invenio_vocabularies.services.schema import VocabularyRelationSchema as VocabularyRelationSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Nested, String
from marshmallow_utils.fields.isodate import ISODateString as _ISODateString
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode

from .parent.access import Agent as BaseAgentSchema

class AgentSchema(BaseAgentSchema):
    user: String

class RemovalReasonSchema(VocabularyRelationSchema):
    id: String

class DeletionPolicySchema(VocabularyRelationSchema):
    id: String

class TombstoneSchema(Schema):
    removal_reason: Nested
    note: _SanitizedUnicode
    removed_by: Nested
    removal_date: _ISODateString
    citation_text: _SanitizedUnicode
    is_visible: Boolean
    deletion_policy: Nested

class DeletionStatusSchema(Schema):
    is_deleted: Boolean
    status: String
