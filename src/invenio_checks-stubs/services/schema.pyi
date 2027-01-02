# Written by rpte-stubs. Put changes into stubs.toml, not here. 453c82b3b334b8c6
from flask_babel.speaklater import LazyString
from marshmallow import Schema
from marshmallow.fields import UUID, Boolean, Enum
from marshmallow_utils.fields import (
    SanitizedHTML as SanitizedHTML,
    SanitizedUnicode as SanitizedUnicode,
    TZDateTime as TZDateTime,
)
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

from ..models import CheckRunStatus as CheckRunStatus

class CheckConfigSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    created: TZDateTime
    updated: TZDateTime
    title: str | LazyString
    description: str | LazyString
    active: Boolean

class CheckRunSchema(Schema, FieldPermissionsMixin):
    class Meta:
        unknown: str

    id: UUID
    created: TZDateTime
    updated: TZDateTime
    started_at: TZDateTime
    finished_at: TZDateTime
    status: Enum
    message: SanitizedUnicode
