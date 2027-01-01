# Written by rpte-stubs. Put changes into stubs.toml, not here. f70aa4e54b57b6a3
from collections.abc import Generator
from typing import Any

from flask_principal import Identity
from invenio_audit_logs.records.api import AuditLog
from invenio_audit_logs.services.service import AuditLogService
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.results import RecordItem, RecordList

type _JSON = dict[str, Any]

class AuditLogItem(RecordItem):
    _data: dict[str, Any] | None
    _errors: list[dict[str, Any]] | None
    _identity: Identity
    _record: AuditLog
    _service: AuditLogService
    _links_tpl: LinksTemplate

    def __init__(
        self,
        service: AuditLogService,
        identity: Identity,
        audit_log: AuditLog,
        errors: list[dict[str, Any]] | None = None,
        links_tpl: LinksTemplate | None = None,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    @property
    def data(self) -> _JSON: ...

class AuditLogList(RecordList):
    @property
    def items(self) -> list[AuditLog]: ...
    @property
    def total(self) -> int: ...
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...
    def to_dict(self) -> _JSON: ...
