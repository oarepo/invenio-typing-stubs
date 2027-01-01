# Written by rpte-stubs. Put changes into stubs.toml, not here. b7c0da8210ec91e5
from typing import Any

from flask_principal import Identity
from invenio_audit_logs.services.config import AuditLogServiceConfig
from invenio_audit_logs.services.results import AuditLogItem, AuditLogList
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.records import RecordService
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper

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
