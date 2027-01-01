# Written by rpte-stubs. Put changes into stubs.toml, not here. 63795d615614f404
from collections.abc import Mapping
from typing import Any

from invenio_audit_logs.services import AuditLogAction as AuditLogAction
from marshmallow.fields import Field

from .context import (
    ParentContext as ParentContext,
    RecordContext as RecordContext,
    RequestContext as RequestContext,
    UserContext as UserContext,
)

class BaseAuditLog(AuditLogAction):
    context: list[Any]
    metadata_schema: Mapping[str, Field]

class RecordBaseAuditLog(BaseAuditLog):
    resource_type: str
    context: list[Any]
    metadata_schema: Mapping[str, Field]

class DraftCreateAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str

class DraftEditAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str

class RecordPublishAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str
    context: list[Any]
    metadata_schema: Mapping[str, Field]

class DraftDeleteAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str

class DraftNewVersionAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str
