# Written by rpte-stubs. Put changes into stubs.toml, not here. 34802e414d595694
from typing import Any

from flask.blueprints import Blueprint
from flask_resources import (
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_audit_logs.resources.config import AuditLogResourceConfig
from invenio_audit_logs.services.service import AuditLogService
from invenio_records_resources.resources.records.resource import (
    RecordResource as RecordResource,
    request_extra_args as request_extra_args,
    request_search_args as request_search_args,
    request_view_args as request_view_args,
)
from invenio_records_resources.resources.records.utils import search_preference as search_preference

type _JSON = dict[str, Any]

class AuditLogResource(RecordResource):
    config: AuditLogResourceConfig  # type: ignore
    service: AuditLogService  # type: ignore

    def create_blueprint(self, **options: str) -> Blueprint: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def search(self) -> tuple[_JSON, int]: ...
    def read(self) -> tuple[_JSON, int]: ...
