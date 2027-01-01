# Written by rpte-stubs. Put changes into stubs.toml, not here. e2f1d6f9a0eff518
from flask.app import Flask
from invenio_audit_logs.services.action import AuditLogAction
from invenio_audit_logs.services.schema import AuditLogSchema

from .resources import AuditLogResource
from .services import AuditLogService

class InvenioAuditLogs(object):
    audit_log_service: AuditLogService
    audit_log_resource: AuditLogResource
    actions_registry: dict[str, type[AuditLogAction]]
    schema_cache: dict[str, type[AuditLogSchema]]

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...
    def load_actions_registry(self) -> None: ...
