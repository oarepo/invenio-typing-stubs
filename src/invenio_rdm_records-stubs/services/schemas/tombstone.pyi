# Written by rpte-stubs. Put changes into stubs.toml, not here. 293c9a235963d792
from invenio_vocabularies.services.schema import VocabularyRelationSchema as VocabularyRelationSchema
from marshmallow import Schema
from marshmallow.fields import Boolean, Nested, String
from marshmallow_utils.fields import ISODateString as ISODateString, SanitizedUnicode as SanitizedUnicode

from .parent.access import Agent as BaseAgentSchema

class AgentSchema(BaseAgentSchema):
    user: String

class RemovalReasonSchema(VocabularyRelationSchema):
    id: String

class DeletionPolicySchema(VocabularyRelationSchema):
    id: String

class TombstoneSchema(Schema):
    removal_reason: Nested
    note: SanitizedUnicode
    removed_by: Nested
    removal_date: ISODateString
    citation_text: SanitizedUnicode
    is_visible: Boolean
    deletion_policy: Nested

class DeletionStatusSchema(Schema):
    is_deleted: Boolean
    status: String
