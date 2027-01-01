# Written by rpte-stubs. Put changes into stubs.toml, not here. 8ff5cb9e91452e59
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from flask_resources import BaseObjectSchema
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
