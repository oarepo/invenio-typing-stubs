# Written by rpte-stubs. Put changes into stubs.toml, not here. ad3bbc341976f228
from typing import Any

from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields import CustomFieldsSchema as CustomFieldsSchema
from invenio_records_resources.services.records.schema import (
    BaseGhostSchema as BaseGhostSchema,
    BaseRecordSchema as BaseRecordSchema,
)
from invenio_vocabularies.contrib.affiliations.schema import AffiliationRelationSchema as BaseAffiliationRelationSchema
from invenio_vocabularies.contrib.awards.schema import FundingRelationSchema as FundingRelationSchema
from invenio_vocabularies.services.schema import VocabularyRelationSchema as VocabularySchema
from marshmallow import Schema, post_load, pre_load
from marshmallow.fields import Boolean, Constant, DateTime, Dict, Integer, List, Nested, String
from marshmallow.validate import Length
from marshmallow_utils.fields.isodate import ISODateString as _ISODateString
from marshmallow_utils.fields.nestedattr import NestedAttribute as _NestedAttribute
from marshmallow_utils.fields.sanitizedhtml import SanitizedHTML as _SanitizedHTML
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.url import URL as _URL
from marshmallow_utils.permissions import FieldPermissionsMixin

def _not_blank(**kwargs: Any) -> Length: ...
def no_longer_than(max: int, **kwargs: Any) -> Length: ...
def is_not_uuid(value: str) -> None: ...

class CommunityAccessSchema(Schema):
    visibility: String
    members_visibility: String
    member_policy: String
    record_policy: String
    record_submission_policy: String
    review_policy: String

class AffiliationRelationSchema(BaseAffiliationRelationSchema):
    class Meta:
        unknown: str

class CommunityMetadataSchema(Schema):
    title: _SanitizedUnicode
    description: _SanitizedUnicode
    curation_policy: _SanitizedHTML
    page: _SanitizedHTML
    type: Nested
    website: _URL
    funding: List
    organizations: List

class AgentSchema(Schema):
    user: String

class RemovalReasonSchema(VocabularySchema):
    id: String

class TombstoneSchema(Schema):
    removal_reason: Nested
    note: _SanitizedUnicode
    removed_by: Nested
    removal_date: _ISODateString
    citation_text: _SanitizedUnicode
    is_visible: Boolean

class DeletionStatusSchema(Schema):
    is_deleted: Boolean
    status: String

class CommunityThemeStyleSchema(Schema):
    font: Dict
    primaryColor: String
    secondaryColor: String
    tertiaryColor: String
    primaryTextColor: String
    secondaryTextColor: String
    tertiaryTextColor: String
    mainHeaderBackgroundColor: String

class CommunityThemeSchema(Schema):
    style: Nested
    brand: String
    enabled: Boolean

class ChildrenSchema(Schema):
    allow: Boolean

class BaseCommunitySchema(BaseRecordSchema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    field_dump_permissions: dict[str, str]
    id: String
    slug: _SanitizedUnicode
    metadata: _NestedAttribute
    access: _NestedAttribute
    custom_fields: _NestedAttribute
    is_verified: Boolean
    theme: Nested
    tombstone: Nested
    deletion_status: Nested
    children: _NestedAttribute

    def post_dump(self, data: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...

class CommunityParentSchema(BaseCommunitySchema): ...

class CommunitySchema(BaseCommunitySchema):
    parent: _NestedAttribute

    def post_dump(self, data: dict[str, Any], many: bool, **kwargs: Any) -> dict[str, Any]: ...
    @post_load(pass_original=True)
    def filter_parent_id(
        self, in_data: dict[str, Any], original_data: dict[str, Any], **kwargs: Any
    ) -> dict[str, Any]: ...
    @pre_load
    def initialize_custom_fields(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @post_load
    def lowercase(self, in_data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

class CommunityFeaturedSchema(Schema):
    id: Integer
    start_date: DateTime

class CommunityGhostSchema(BaseGhostSchema):
    id: _SanitizedUnicode
    metadata: Constant
