# Written by rpte-stubs. Put changes into stubs.toml, not here. d3899c0d652ebf22
from marshmallow import Schema
from marshmallow.fields import Boolean, Constant, Email, Integer, List, Nested, String
from marshmallow_utils.fields.isodate import ISODateString as _ISODateString
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.tzdatetime import TZDateTime as _TZDateTime
from marshmallow_utils.permissions import FieldPermissionsMixin

from ..fields import SanitizedHTML as SanitizedHTML

class GrantSubject(Schema):
    id: String
    type: String

class Grant(Schema):
    permission: String
    subject: Nested
    origin: String
    message: _SanitizedUnicode
    notify: Boolean

class Grants(Schema):
    grants: List

class SecretLink(Schema):
    id: String
    created_at: _TZDateTime
    expires_at: _ISODateString
    permission: String
    description: _SanitizedUnicode
    origin: String
    token: _SanitizedUnicode

class Agent(Schema):
    user: String

class AccessSettingsSchema(Schema):
    allow_user_requests: Boolean
    allow_guest_requests: Boolean
    accept_conditions_text: SanitizedHTML
    secret_link_expiration: Integer

class ParentAccessSchema(Schema, FieldPermissionsMixin):
    field_dump_permissions: dict[str, str]
    grants: List
    owned_by: Nested
    links: List
    settings: Nested

class RequestAccessSchema(Schema):
    permission: Constant
    email: Email
    full_name: _SanitizedUnicode
    message: _SanitizedUnicode
    consent_to_share_personal_data: String
