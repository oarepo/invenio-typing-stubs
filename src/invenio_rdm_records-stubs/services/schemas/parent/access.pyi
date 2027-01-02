# Written by rpte-stubs. Put changes into stubs.toml, not here. d22c7ced6392ddf3
from collections.abc import Mapping

from marshmallow import Schema
from marshmallow.fields import Boolean, Constant, Email, Integer, List, Nested, String
from marshmallow_utils.fields import (
    ISODateString as ISODateString,
    SanitizedUnicode as SanitizedUnicode,
    TZDateTime as TZDateTime,
)
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

from ..fields import SanitizedHTML as SanitizedHTML

class GrantSubject(Schema):
    id: String
    type: String

class Grant(Schema):
    permission: String
    subject: Nested
    origin: String
    message: SanitizedUnicode
    notify: Boolean

class Grants(Schema):
    grants: List

class SecretLink(Schema):
    id: String
    created_at: TZDateTime
    expires_at: ISODateString
    permission: String
    description: SanitizedUnicode
    origin: String
    token: SanitizedUnicode

class Agent(Schema):
    user: String

class AccessSettingsSchema(Schema):
    allow_user_requests: Boolean
    allow_guest_requests: Boolean
    accept_conditions_text: SanitizedHTML
    secret_link_expiration: Integer

class ParentAccessSchema(Schema, FieldPermissionsMixin):
    field_dump_permissions: Mapping[str, str]
    grants: List
    owned_by: Nested
    links: List
    settings: Nested

class RequestAccessSchema(Schema):
    permission: Constant
    email: Email
    full_name: SanitizedUnicode
    message: SanitizedUnicode
    consent_to_share_personal_data: String
