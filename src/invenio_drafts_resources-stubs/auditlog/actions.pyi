# Written by rpte-stubs. Put changes into stubs.toml, not here. 45938cc556c61daf
from collections.abc import Mapping

from invenio_audit_logs.services import AuditLogAction
from marshmallow.fields import Field

from .context import ParentContext, RecordContext, RequestContext, UserContext

class BaseAuditLog(AuditLogAction):
    context: list[RequestContext | UserContext]
    metadata_schema: Mapping[str, Field]

class RecordBaseAuditLog(BaseAuditLog):
    resource_type: str
    context: list[ParentContext | RequestContext | UserContext]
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
    context: list[ParentContext | RecordContext | RequestContext | UserContext]
    metadata_schema: Mapping[str, Field]

class DraftDeleteAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str

class DraftNewVersionAuditLog(RecordBaseAuditLog):
    id: str
    message_template: str
