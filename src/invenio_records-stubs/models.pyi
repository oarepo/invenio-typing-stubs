# Written by rpte-stubs. Put changes into stubs.toml, not here. d046c098f4f7f602
from typing import Any
from uuid import UUID

from _typeshed import Incomplete
from invenio_db import db as db
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.elements import BinaryExpression

type _JSON = dict[str, Any]

class RecordMetadataBase(db.Timestamp):
    encoder: Incomplete | None
    id: InstrumentedAttribute[str | UUID | None]
    json: InstrumentedAttribute[dict[str, Any] | None]
    version_id: InstrumentedAttribute[int]
    __mapper_args__: dict[str, InstrumentedAttribute[int]]

    def __init__(self, data: dict[str, Any] | None = None, **kwargs: Any) -> None: ...
    @hybrid_property
    def is_deleted(self) -> bool | BinaryExpression: ...
    @is_deleted.setter
    def is_deleted(self, value: bool) -> None: ...
    @property
    def data(self) -> dict[str, Any] | None: ...
    @data.setter
    def data(self, value: dict[str, Any]) -> None: ...
    @classmethod
    def encode(cls, value: _JSON | None) -> _JSON | None: ...
    @classmethod
    def decode(cls, json: _JSON | None) -> _JSON | None: ...

class RecordMetadata(db.Model, RecordMetadataBase):
    __tablename__: str
    __versioned__: dict[str, Incomplete]

__all__ = ("RecordMetadata", "RecordMetadataBase")
