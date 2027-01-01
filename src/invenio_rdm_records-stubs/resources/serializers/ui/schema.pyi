# Written by rpte-stubs. Put changes into stubs.toml, not here. f1a062ec6996b929
from typing import Any

from flask_resources import BaseObjectSchema as BaseObjectSchema
from invenio_communities.communities.resources.ui_schema import (
    _community_permission_check as _community_permission_check,
)
from invenio_i18n import get_locale as get_locale, lazy_gettext as _
from invenio_records_resources.services.custom_fields import CustomFieldsSchemaUI as CustomFieldsSchemaUI
from invenio_vocabularies.contrib.awards.serializer import AwardL10NItemSchema as AwardL10NItemSchema
from invenio_vocabularies.contrib.funders.serializer import FunderL10NItemSchema as FunderL10NItemSchema
from invenio_vocabularies.resources import L10NString as L10NString, VocabularyL10Schema as VocabularyL10Schema
from marshmallow import Schema, post_dump, pre_dump
from marshmallow.fields import Boolean, Dict, Function, List, Method, Nested, Raw, String
from marshmallow.utils import _Missing
from marshmallow_utils.fields import SanitizedHTML as SanitizedHTML
from marshmallow_utils.fields.babel import BabelGettextDictField, FormatDate as _FormatDate, FormatEDTF as _FormatEDTF
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.strippedhtml import StrippedHTML as _StrippedHTML

from ....services.request_policies import RDMRecordDeletionPolicy as RDMRecordDeletionPolicy
from ....services.schemas.fields import SanitizedHTML as SanitizedHTML
from ....utils import simple_deepcopy as simple_deepcopy
from .fields import AccessStatusField as AccessStatusField

type _JSON = dict[str, Any]

def current_default_locale() -> str: ...
def make_affiliation_index(
    attr: str, obj: dict[str, Any], *args: Any
) -> dict[str, list[dict[str, Any] | list[int | str | None]]] | _Missing: ...
def record_version(obj: dict[str, Any]) -> str | None: ...
def get_coordinates(obj: dict[str, Any]) -> list[float]: ...

class RelatedIdentifiersSchema(Schema):
    identifier: String
    relation_type: Nested
    scheme: String
    resource_type: Nested

class AdditionalTitlesSchema(Schema):
    title: String
    type: Nested
    lang: Nested

class AdditionalDescriptionsSchema(Schema):
    description: SanitizedHTML
    type: Nested
    lang: Nested

class DatesSchema(Schema):
    date: String
    type: Nested
    description: _StrippedHTML

class RightsSchema(VocabularyL10Schema):
    description: BabelGettextDictField
    icon: String
    link: String
    props: Dict

class FundingSchema(Schema):
    award: Nested
    funder: Nested

class GeometrySchema(Schema):
    type: String
    coordinates: Function

class IdentifierSchema(Schema):
    scheme: String
    identifier: String

class FeatureSchema(Schema):
    place: _SanitizedUnicode
    description: _SanitizedUnicode
    geometry: Nested
    identifiers: List

class LocationSchema(Schema):
    features: List

class MeetingSchema(Schema):
    acronym: _SanitizedUnicode
    dates: _SanitizedUnicode
    place: _SanitizedUnicode
    session_part: _SanitizedUnicode
    session: _SanitizedUnicode
    title: _SanitizedUnicode
    url: _SanitizedUnicode

def compute_publishing_information(obj: dict[str, Any]) -> _Missing: ...

class TombstoneSchema(Schema):
    removal_reason: Nested
    note: String
    removed_by: Raw
    removal_date_l10n_medium: _FormatEDTF
    removal_date_l10n_long: _FormatEDTF
    citation_text: String
    is_visible: Boolean
    deletion_policy: Method

    def get_policy_description(self, obj: _JSON) -> str | None: ...

def set_community_ui_permissions(community: dict[str, Any]) -> None: ...

class UIRecordSchema(BaseObjectSchema):
    object_key: str
    publication_date_l10n_medium: _FormatEDTF
    publication_date_l10n_long: _FormatEDTF
    created_date_l10n_long: _FormatDate
    updated_date_l10n_long: _FormatDate
    resource_type: Nested
    additional_titles: List
    custom_fields: Nested
    publishing_information: Function
    conference: Nested
    access_status: AccessStatusField
    creators: Function
    contributors: Function
    languages: List
    description_stripped: _StrippedHTML
    version: Function
    related_identifiers: List
    additional_descriptions: List
    dates: List
    rights: List
    is_draft: Boolean
    funding: List
    tombstone: Nested
    locations: Nested

    @post_dump(pass_original=True)
    def mask_removed_by(self, obj: _JSON, orig: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...
    @pre_dump
    def add_communities_permissions_and_roles(self, obj: _JSON, **kwargs: Any) -> dict[str, Any]: ...
    @post_dump
    def hide_tombstone(self, obj: _JSON, **kwargs: Any) -> dict[str, Any]: ...
