# Written by rpte-stubs. Put changes into stubs.toml, not here. 5cdd9148ffd7c127
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_audit_logs.services.results import AuditLogItem
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.uow import Operation as Operation, RecordCommitOp as RecordCommitOp

from ..proxies import current_audit_logs_service as current_audit_logs_service

class AuditLogOp(Operation):
    data: dict[str, Any] | None
    identity: Identity
    result: AuditLogItem | None

    def __init__(self, data: dict[str, Any] | None, identity: Identity = ...) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...

class AuditRecordCommitOp(RecordCommitOp):
    def on_commit(self, uow: UnitOfWork) -> dict[str, Any]: ...
