# Written by rpte-stubs. Put changes into stubs.toml, not here. 8257120b203ac5d5
from enum import Enum
from logging import Logger
from uuid import UUID

from flask_babel.speaklater import LazyString
from invenio_db import db as db
from invenio_i18n import lazy_gettext as _
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.schema import Index

from .errors import (
    PIDAlreadyExists as PIDAlreadyExists,
    PIDDoesNotExistError as PIDDoesNotExistError,
    PIDInvalidAction as PIDInvalidAction,
    PIDObjectAlreadyAssigned as PIDObjectAlreadyAssigned,
)

logger: Logger
PID_STATUS_TITLES: dict[str, LazyString]

class PIDStatus(Enum):
    __order__ = "NEW RESERVED REGISTERED REDIRECTED DELETED"
    NEW = "N"
    RESERVED = "K"
    REGISTERED = "R"
    REDIRECTED = "M"
    DELETED = "D"

    def __init__(self, value: str) -> None: ...
    def __eq__(self, other: object) -> bool: ...
    def __str__(self) -> str: ...
    @property
    def title(self) -> LazyString: ...

class PersistentIdentifier(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[Index, Index, Index]
    id: InstrumentedAttribute[int]
    pid_type: InstrumentedAttribute[str]
    pid_value: InstrumentedAttribute[str]
    pid_provider: InstrumentedAttribute[str | None]
    status: InstrumentedAttribute[PIDStatus]
    object_type: InstrumentedAttribute[str | None]
    object_uuid: InstrumentedAttribute[UUID | None]

    @classmethod
    def create(
        cls,
        pid_type: str,
        pid_value: str,
        pid_provider: str | None = None,
        status: PIDStatus = ...,
        object_type: str | None = None,
        object_uuid: str | UUID | None = None,
    ) -> PersistentIdentifier: ...
    @classmethod
    def get(cls, pid_type: str, pid_value: str | None, pid_provider: str | None = None) -> PersistentIdentifier: ...
    @classmethod
    def get_by_object(cls, pid_type: str, object_type: str, object_uuid: str | UUID | None) -> PersistentIdentifier: ...
    def has_object(self) -> bool: ...
    def get_assigned_object(self, object_type: str | None = None) -> UUID: ...
    def assign(self, object_type: str, object_uuid: str | UUID | None, overwrite: bool = False) -> bool: ...
    def unassign(self) -> bool: ...
    def get_redirect(self) -> PersistentIdentifier: ...
    def redirect(self, pid: PersistentIdentifier) -> bool: ...
    def reserve(self) -> bool: ...
    def register(self) -> bool: ...
    def delete(self) -> bool: ...
    def sync_status(self, status: PIDStatus) -> bool: ...
    def is_redirected(self) -> bool: ...
    def is_registered(self) -> bool: ...
    def is_deleted(self) -> bool: ...
    def is_new(self) -> bool: ...
    def is_reserved(self) -> bool: ...
    def __repr__(self) -> str: ...

class Redirect(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    pid_id: InstrumentedAttribute[int]
    pid: InstrumentedAttribute[PersistentIdentifier]

class RecordIdentifier(db.Model):
    __tablename__: str
    recid: InstrumentedAttribute[int]

    @classmethod
    def next(cls) -> int: ...
    @classmethod
    def max(cls) -> int: ...
    @classmethod
    def _set_sequence(cls, val: int) -> None: ...
    @classmethod
    def insert(cls, val: int) -> None: ...

__all__ = ("PIDStatus", "PersistentIdentifier", "RecordIdentifier", "Redirect")
