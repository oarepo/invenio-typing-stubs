# Written by rpte-stubs. Put changes into stubs.toml, not here. 41eb3e5489f2fc12
from typing import Any

from flask.blueprints import Blueprint
from invenio_audit_logs.resources.config import AuditLogResourceConfig
from invenio_audit_logs.services.service import AuditLogService
from invenio_records_resources.resources.records.resource import RecordResource

type _JSON = dict[str, Any]

class AuditLogResource(RecordResource):
    config: AuditLogResourceConfig  # type: ignore
    service: AuditLogService  # type: ignore

    def create_blueprint(self, **options: str) -> Blueprint: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
