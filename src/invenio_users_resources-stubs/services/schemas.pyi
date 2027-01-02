# Written by rpte-stubs. Put changes into stubs.toml, not here. 40101d0f03c88d18
from collections.abc import Mapping
from typing import Any

from invenio_access.permissions import system_user_id as system_user_id
from invenio_accounts.models import DomainCategory as DomainCategory
from invenio_accounts.profiles.schemas import (
    validate_locale as validate_locale,
    validate_timezone as validate_timezone,
    validate_visibility as validate_visibility,
)
from invenio_accounts.utils import DomainStatus as DomainStatus
from invenio_i18n import gettext as _t, lazy_gettext as _
from invenio_records_resources.services.records.schema import (
    BaseGhostSchema as BaseGhostSchema,
    BaseRecordSchema as BaseRecordSchema,
)
from invenio_users_resources.records.api import UserAggregate
from marshmallow import Schema, post_load, pre_load, validates_schema
from marshmallow.fields import Boolean, Constant, Dict, Email, Integer, List, Method, Nested, String
from marshmallow_utils.context import context_schema as context_schema
from marshmallow_utils.fields import Links as Links, SanitizedUnicode as SanitizedUnicode, TZDateTime as TZDateTime
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

class DomainInfoSchema(Schema):
    status: String
    tld: String
    flagged: Boolean

class IdentitiesSchema(Schema):
    github: String
    orcid: String

class UserPreferencesSchema(Schema):
    visibility: String
    email_visibility: String
    locale: String
    timezone: String

class UserProfileSchema(Schema):
    full_name: String
    affiliations: String

def validate_username(value: str) -> None: ...

class UserSchema(BaseRecordSchema, FieldPermissionsMixin):
    field_dump_permissions: Mapping[str, str]
    id: String
    active: Boolean
    confirmed: Boolean
    blocked: Boolean
    verified: Boolean
    status: String
    visibility: String
    is_current_user: Method
    email: Email
    domain: String
    domaininfo: Nested
    identities: Nested
    username: String
    profile: Dict
    preferences: Nested
    blocked_at: TZDateTime
    verified_at: TZDateTime
    confirmed_at: TZDateTime
    current_login_at: TZDateTime
    current_login_ip: String
    last_login_at: TZDateTime
    last_login_ip: String
    login_count: Integer
    created: TZDateTime
    updated: TZDateTime

    def is_self(self, obj: UserAggregate) -> bool: ...

class GroupSchema(BaseRecordSchema):
    id: String
    name: String
    title: String
    description: SanitizedUnicode
    provider: String
    is_managed: Boolean

class UserGhostSchema(BaseGhostSchema):
    id: SanitizedUnicode
    profile: Constant
    username: Constant

class AnonymousSchema(Schema):
    id: SanitizedUnicode
    is_anonymous: Constant
    profile: Constant
    username: Constant
    email: Constant

class SystemUserSchema(BaseGhostSchema):
    id: Constant
    profile: Constant
    username: Constant
    email: Constant

class NotificationPreferences(Schema):
    enabled: Boolean

class DomainOrgSchema(Schema):
    id: Integer
    pid: String
    name: String
    props: Dict
    is_parent: Boolean

    @validates_schema
    def validate_props(self, data: dict[str, str | dict[str, str]], **kwargs: Any) -> None: ...

def validate_domain(value: str) -> None: ...

class DomainSchema(Schema):
    id: String
    domain: String
    tld: String
    status: Integer
    status_name: String
    category: Integer
    category_name: String
    flagged: Boolean
    flagged_source: String
    org: List
    num_users: Integer
    num_active: Integer
    num_inactive: Integer
    num_confirmed: Integer
    num_verified: Integer
    num_blocked: Integer
    created: TZDateTime
    updated: TZDateTime
    links: Links

    class Meta:
        unknown: str

    @pre_load
    def preprocess(self, data: dict[str, str], **kwargs: Any) -> dict[str, str]: ...
    @post_load
    def postprocess(self, data: dict[str, str | None], **kwargs: Any) -> dict[str, int | DomainStatus | str | None]: ...
    @validates_schema
    def validate_category(self, data: dict[str, str | None], **kwargs: Any) -> None: ...
