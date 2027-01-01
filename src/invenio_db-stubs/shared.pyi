# Written by rpte-stubs. Put changes into stubs.toml, not here. 735c32d7e6ae3774
from datetime import datetime
from typing import Any

from flask_sqlalchemy import SQLAlchemy as FlaskSQLAlchemy
from flask_sqlalchemy.model import Model
from flask_sqlalchemy.session import Session as BaseSession
from sqlalchemy import event
from sqlalchemy.dialects.postgresql.psycopg2 import PGDialect_psycopg2
from sqlalchemy.engine.base import Connection, Engine
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.sql.schema import MetaData as _MetaData
from sqlalchemy.sql.sqltypes import DateTime as _DateTime
from sqlalchemy.types import TypeDecorator

NAMING_CONVENTION: dict
metadata: _MetaData

class UTCDateTime(TypeDecorator):
    impl: _DateTime
    cache_ok: bool

    def process_bind_param(self, value: datetime | None, dialect: PGDialect_psycopg2) -> datetime | None: ...
    def process_result_value(self, value: datetime | None, dialect: PGDialect_psycopg2) -> datetime | None: ...

class Timestamp:
    created: InstrumentedAttribute[datetime]
    updated: InstrumentedAttribute[datetime]

@event.listens_for(Timestamp, "before_update", propagate=True)
def timestamp_before_update(mapper: Mapper, connection: Connection, target: Model) -> None: ...

class SQLAlchemy(FlaskSQLAlchemy):
    def __getattr__(self, name: str) -> Any: ...

class Session(BaseSession):
    def get_bind(self, *args: Any, **kwargs: Any) -> Engine: ...

db: SQLAlchemy
