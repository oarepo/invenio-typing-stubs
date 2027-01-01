# Written by rpte-stubs. Put changes into stubs.toml, not here. 808a06a151b3ecbd
from flask_babel.speaklater import LazyString
from marshmallow import Schema
from marshmallow.fields import UUID, Boolean, Enum
from marshmallow_utils.fields.sanitizedunicode import SanitizedUnicode as _SanitizedUnicode
from marshmallow_utils.fields.tzdatetime import TZDateTime as _TZDateTime
from marshmallow_utils.permissions import FieldPermissionsMixin

from ..models import CheckRunStatus as CheckRunStatus

class CheckConfigSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    created: _TZDateTime
    updated: _TZDateTime
    title: str | LazyString
    description: str | LazyString
    active: Boolean

class CheckRunSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    created: _TZDateTime
    updated: _TZDateTime
    started_at: _TZDateTime
    finished_at: _TZDateTime
    status: Enum
    message: _SanitizedUnicode
