# Written by rpte-stubs. Put changes into stubs.toml, not here. e2d9839b7294286f
from typing import Any, Self

from flask_principal import Need
from flask_sqlalchemy.query import Query
from invenio_accounts.models import Role as Role, User
from invenio_db import db
from sqlalchemy.engine.base import Connection
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.sql.schema import UniqueConstraint as _UniqueConstraint
from werkzeug.local import LocalProxy

class ActionNeedMixin:
    id: InstrumentedAttribute[int]
    action: InstrumentedAttribute[str]
    exclude: InstrumentedAttribute[bool]
    argument: InstrumentedAttribute[str | None]

    @classmethod
    def create(cls, action: Need | LocalProxy, **kwargs: Any) -> Self: ...
    @classmethod
    def allow(cls, action: Need | LocalProxy, **kwargs: Any) -> Self: ...
    @classmethod
    def deny(cls, action: LocalProxy, **kwargs: Any) -> Self: ...
    @classmethod
    def query_by_action(cls, action: Need | LocalProxy, argument: str | None = None) -> Query: ...
    @property
    def need(self) -> Need: ...

class ActionUsers(ActionNeedMixin, db.Model):
    __tablename__: str
    __table_args__: tuple[_UniqueConstraint]
    user_id: InstrumentedAttribute[int]
    user: InstrumentedAttribute[User]

    @property
    def need(self) -> Need: ...

class ActionRoles(ActionNeedMixin, db.Model):
    __tablename__: str
    __table_args__: tuple[_UniqueConstraint]
    role_id: InstrumentedAttribute[str]
    role: InstrumentedAttribute[Role]

    @property
    def need(self) -> Need: ...

class ActionSystemRoles(ActionNeedMixin, db.Model):
    __tablename__: str
    __table_args__: tuple[_UniqueConstraint]
    role_name: InstrumentedAttribute[str]

    @classmethod
    def create(cls, action: Need, **kwargs: Any) -> ActionSystemRoles: ...
    @validates("role_name")
    def validate_role_name(self, key: str, role_name: str) -> str: ...
    @property
    def need(self) -> Need: ...

def get_action_cache_key(name: str, argument: int | str | None) -> str: ...
def removed_or_inserted_action(mapper: Mapper, connection: Connection, target: ActionRoles | ActionUsers) -> None: ...
def changed_action(
    mapper: Mapper, connection: Connection, target: ActionRoles | ActionSystemRoles | ActionUsers
) -> None: ...
