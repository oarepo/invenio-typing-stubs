# Written by rpte-stubs. Put changes into stubs.toml, not here. bd061662945d8f07
from invenio_audit_logs.services.action import AuditLogAction
from invenio_audit_logs.services.schema import AuditLogSchema
from invenio_audit_logs.services.service import AuditLogService
from werkzeug.local import LocalProxy

current_audit_logs_service: AuditLogService
current_audit_logs_actions_registry: dict[str, type[AuditLogAction]]
current_audit_logs_resolvers: LocalProxy
current_audit_logs_schema_cache: dict[str, type[AuditLogSchema]]
