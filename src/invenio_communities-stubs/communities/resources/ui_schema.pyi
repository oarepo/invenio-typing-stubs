# Written by rpte-stubs. Put changes into stubs.toml, not here. b9c928201c793527
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from flask_resources import BaseObjectSchema as BaseObjectSchema
from idutils import detect_identifier_schemes as detect_identifier_schemes, to_url as to_url
from invenio_communities.communities.schema import CommunityThemeSchema as CommunityThemeSchema
from invenio_communities.proxies import current_communities as current_communities
from invenio_i18n import get_locale as get_locale, lazy_gettext as _
from invenio_records_resources.services.custom_fields import CustomFieldsSchemaUI as CustomFieldsSchemaUI
from invenio_vocabularies.contrib.awards.serializer import AwardL10NItemSchema as AwardL10NItemSchema
from invenio_vocabularies.contrib.funders.serializer import FunderL10NItemSchema as FunderL10NItemSchema
from invenio_vocabularies.resources import VocabularyL10Schema as VocabularyL10Schema
from marshmallow import Schema
from marshmallow.fields import Boolean, Function, List, Method, Nested, String
from marshmallow_utils.fields.babel import FormatEDTF as _FormatEDTF

def _community_permission_check(action: str, community: dict[str, Any], identity: Identity) -> bool: ...
def mask_removed_by(obj: dict[str, Any]) -> LazyString: ...

class TombstoneSchema(Schema):
    removal_reason: Nested
    note: String
    removed_by: Function
    removal_date_l10n_medium: _FormatEDTF
    removal_date_l10n_long: _FormatEDTF
    citation_text: String
    is_visible: Boolean

class FundingSchema(Schema):
    award: Nested
    funder: Nested

class UICommunitySchema(BaseObjectSchema):
    object_key: str
    type: Nested
    funding: List
    tombstone: Nested
    organizations: Method
    theme: Nested
    custom_fields: Nested
    permissions: Method

    def get_organizations(self, obj: dict[str, Any]) -> list[dict[str, Any]]: ...
    def get_permissions(self, obj: dict[str, Any]) -> dict[str, bool]: ...
    def post_dump(self, data: dict[str, Any], original: Any, many: bool, **kwargs: Any) -> dict[str, Any]: ...

class TypesSchema(Schema):
    types: List
