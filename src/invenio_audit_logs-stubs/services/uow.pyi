# Written by rpte-stubs. Put changes into stubs.toml, not here. ac7373d5f9df9507
from typing import Any

from flask_principal import Identity
from invenio_audit_logs.services.results import AuditLogItem
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.uow import Operation, RecordCommitOp

class AuditLogOp(Operation):
    data: dict[str, Any] | None
    identity: Identity
    result: AuditLogItem | None

    def __init__(self, data: dict[str, Any] | None, identity: Identity = ...) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...

class AuditRecordCommitOp(RecordCommitOp):
    def on_commit(self, uow: UnitOfWork) -> dict[str, Any]: ...
