# Written by rpte-stubs. Put changes into stubs.toml, not here. 2a2a4d971f7fdd50
from typing import Any

from flask_principal import Identity
from invenio_audit_logs.services.config import AuditLogServiceConfig
from invenio_audit_logs.services.results import AuditLogItem, AuditLogList
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.base.links import LinksTemplate as LinksTemplate
from invenio_records_resources.services.records import RecordService as RecordService
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper as ServiceSchemaWrapper
from invenio_records_resources.services.uow import unit_of_work as unit_of_work

from ..proxies import current_audit_logs_schema_cache as current_audit_logs_schema_cache
from .uow import AuditRecordCommitOp as AuditRecordCommitOp

type _JSON = dict[str, Any]

class AuditLogService(RecordService):
    config: AuditLogServiceConfig  # type: ignore

    def _get_schema(self, action: str) -> ServiceSchemaWrapper: ...
    def create(
        self, identity: Identity, data: _JSON, raise_errors: bool = True, uow: UnitOfWork | None = None
    ) -> AuditLogItem | None: ...
    def read(self, identity: Identity, id_: str, **kwargs: Any) -> AuditLogItem: ...
    def search(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> AuditLogList: ...
