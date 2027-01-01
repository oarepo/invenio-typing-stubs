# Written by rpte-stubs. Put changes into stubs.toml, not here. c40cc57da0fee499
from flask.app import Flask
from invenio_audit_logs.services.action import AuditLogAction
from invenio_audit_logs.services.schema import AuditLogSchema
from invenio_base.utils import entry_points as entry_points

from . import config as config
from .resources import AuditLogResource as AuditLogResource, AuditLogResourceConfig as AuditLogResourceConfig
from .services import AuditLogService as AuditLogService, AuditLogServiceConfig as AuditLogServiceConfig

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
