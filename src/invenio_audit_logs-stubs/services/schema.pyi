# Written by rpte-stubs. Put changes into stubs.toml, not here. edafbf79104718c1
from typing import Any

from _typeshed import Incomplete
from invenio_audit_logs.records.api import AuditLog
from marshmallow import Schema, pre_dump, pre_load
from marshmallow.fields import DateTime, Email, Nested, String

class ResourceSchema(Schema):
    type: String
    id: String

class MetadataSchema(Schema):
    class Meta:
        unknown: str

class UserSchema(Schema):
    class Meta:
        unknown: str

    id: String
    username: String
    email: Email

    @pre_load
    def serialize_user(self, obj: dict[str, str], **kwargs: Any) -> dict[str, str]: ...

class AuditLogSchema(Schema):
    class Meta:
        unknown: str

    id: String
    created: DateTime
    action: String
    resource: Nested
    metadata: Nested
    user: Nested
    user_id: String
    resource_type: String

    @pre_dump
    def add_timestamp(self, obj: Incomplete | AuditLog, **kwargs: Any) -> Incomplete | AuditLog: ...
