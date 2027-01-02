# Written by rpte-stubs. Put changes into stubs.toml, not here. 03016923aac7de47
import enum
from datetime import datetime
from typing import Any
from uuid import UUID

from invenio_checks.base import Check
from invenio_communities.communities.records.models import CommunityMetadata as CommunityMetadata
from invenio_db import db as db
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import Index, UniqueConstraint
from sqlalchemy.sql.sqltypes import JSON as _JSON2

from .proxies import current_checks_registry as current_checks_registry

JSON: _JSON2

class Severity(enum.Enum):
    INFO = "I"
    WARN = "W"
    FAIL = "F"

    @property
    def error_value(self) -> str: ...

class CheckConfig(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    community_id: InstrumentedAttribute[UUID | None]
    check_id: InstrumentedAttribute[str]
    params: InstrumentedAttribute[dict[str, list[dict[str, Any]]]]
    severity: InstrumentedAttribute[Severity]
    enabled: InstrumentedAttribute[bool]
    target_type: InstrumentedAttribute[str]

    @property
    def check_cls(self) -> type[Check]: ...
    @validates("check_id")
    def validate_check_id(self, key: str, check_id: str) -> str: ...

class CheckRunStatus(enum.Enum):
    PENDING = "P"
    RUNNING = "R"
    COMPLETED = "C"
    ERROR = "E"

class CheckRun(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    config_id: InstrumentedAttribute[UUID]
    config: InstrumentedAttribute[CheckConfig]
    record_id: InstrumentedAttribute[UUID]
    is_draft: InstrumentedAttribute[bool]
    revision_id: InstrumentedAttribute[int | None]
    start_time: InstrumentedAttribute[datetime | None]
    end_time: InstrumentedAttribute[datetime | None]
    status: InstrumentedAttribute[CheckRunStatus]
    state: InstrumentedAttribute[dict[str, Any]]
    result: InstrumentedAttribute[dict[str, Any]]
    __table_args__: tuple[Index, UniqueConstraint]

    @property
    def overall_severity(self) -> str: ...
