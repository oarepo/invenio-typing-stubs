# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f8bdf0fa237aa46
from datetime import datetime
from ipaddress import IPv4Address
from typing import Any

from flask_security import RoleMixin, UserMixin
from flask_sqlalchemy.query import Query
from flask_sqlalchemy.table import _Table
from invenio_db import db as db
from sqlalchemy.ext.hybrid import Comparator, hybrid_property
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.collections import InstrumentedList
from sqlalchemy.sql.elements import BinaryExpression
from sqlalchemy.sql.schema import Index
from sqlalchemy.sql.sqltypes import JSON
from werkzeug.local import LocalProxy

from .errors import AlreadyLinkedError as AlreadyLinkedError
from .profiles import UserPreferenceDict as UserPreferenceDict, UserProfileDict as UserProfileDict
from .utils import (
    DomainStatus as DomainStatus,
    sanitize_full_name as sanitize_full_name,
    split_emailaddr as split_emailaddr,
    validate_username as validate_username,
)

type _CurrentUser = User | LocalProxy[Any]
type _JSON = dict[str, Any]

json_field: JSON
userrole: _Table

class CaseInsensitiveComparator(Comparator):
    def __eq__(self, other: object) -> BinaryExpression: ...

class Role(db.Model, db.Timestamp, RoleMixin):
    __tablename__: str
    _id: InstrumentedAttribute[str]
    _name: InstrumentedAttribute[str | None]
    description: InstrumentedAttribute[str | None]
    is_managed: InstrumentedAttribute[bool]
    version_id: InstrumentedAttribute[int]
    __mapper_args__: dict[str, InstrumentedAttribute[int]]

    def __init__(self, **kwargs: Any) -> None: ...
    @hybrid_property
    def id(self) -> str: ...
    @id.setter
    def id(self, value: str) -> None: ...
    @hybrid_property
    def name(self) -> str: ...
    @name.setter
    def name(self, value: str) -> None: ...
    def __str__(self) -> str: ...

class User(db.Model, db.Timestamp, UserMixin):
    __tablename__: str
    id: InstrumentedAttribute[int]
    _username: InstrumentedAttribute[str | None]
    _displayname: InstrumentedAttribute[str | None]
    _email: InstrumentedAttribute[str | None]
    domain: InstrumentedAttribute[str | None]
    password: InstrumentedAttribute[str | None]
    active: InstrumentedAttribute[bool | None]
    confirmed_at: InstrumentedAttribute[datetime | None]
    roles: InstrumentedAttribute[InstrumentedList[Role]]
    version_id: InstrumentedAttribute[int]
    _user_profile: InstrumentedAttribute[dict[str, str] | UserProfileDict]
    _preferences: InstrumentedAttribute[dict[str, Any] | UserPreferenceDict]
    __mapper_args__: dict[str, InstrumentedAttribute[int]]
    login_info: InstrumentedAttribute[LoginInformation | None]
    blocked_at: InstrumentedAttribute[datetime | None]
    verified_at: InstrumentedAttribute[datetime | None]

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @hybrid_property
    def username(self) -> str | None: ...
    @username.setter
    def username(self, username: str | None) -> None: ...
    def username(cls) -> CaseInsensitiveComparator: ...
    @hybrid_property
    def email(self) -> InstrumentedAttribute | str: ...
    @email.setter
    def email(self, email: str) -> None: ...
    @hybrid_property
    def user_profile(self) -> _JSON: ...
    @user_profile.setter
    def user_profile(self, value: dict[str, str]) -> None: ...
    @hybrid_property
    def preferences(self) -> _JSON: ...
    @preferences.setter
    def preferences(self, value: dict[str, str]) -> None: ...
    def _get_login_info_attr(self, attr_name: str) -> datetime | int | IPv4Address | None: ...
    def _set_login_info_attr(self, attr_name: str, value: datetime | int | IPv4Address | str) -> None: ...
    @property
    def current_login_at(self) -> datetime | None: ...
    @property
    def current_login_ip(self) -> IPv4Address | None: ...
    @property
    def last_login_at(self) -> datetime | None: ...
    @property
    def last_login_ip(self) -> IPv4Address | None: ...
    @property
    def login_count(self) -> int | None: ...
    @current_login_at.setter
    def current_login_at(self, value: datetime) -> None: ...
    @current_login_ip.setter
    def current_login_ip(self, value: str) -> None: ...
    @last_login_at.setter
    def last_login_at(self, value: datetime) -> None: ...
    @last_login_ip.setter
    def last_login_ip(self, value: IPv4Address) -> None: ...
    @login_count.setter
    def login_count(self, value: int) -> None: ...
    def __str__(self) -> str: ...

class LoginInformation(db.Model):
    __tablename__: str
    user_id: InstrumentedAttribute[int]
    user: InstrumentedAttribute[User]
    last_login_at: InstrumentedAttribute[datetime | None]
    current_login_at: InstrumentedAttribute[datetime | None]
    last_login_ip: InstrumentedAttribute[IPv4Address | None]
    current_login_ip: InstrumentedAttribute[IPv4Address | str | None]
    login_count: InstrumentedAttribute[int | None]

    @validates("last_login_ip", "current_login_ip")
    def validate_ip(self, key: str, value: IPv4Address | str) -> IPv4Address | str: ...

class SessionActivity(db.Model, db.Timestamp):
    __tablename__: str
    sid_s: InstrumentedAttribute[str]
    user_id: InstrumentedAttribute[int | None]
    user: InstrumentedAttribute[User | None]
    ip: InstrumentedAttribute[str | None]
    country: InstrumentedAttribute[str | None]
    browser: InstrumentedAttribute[str | None]
    browser_version: InstrumentedAttribute[str | None]
    os: InstrumentedAttribute[str | None]
    device: InstrumentedAttribute[str | None]

    @classmethod
    def query_by_expired(cls) -> Query: ...
    @classmethod
    def query_by_user(cls, user_id: str) -> Query: ...
    @classmethod
    def is_current(cls, sid_s: str) -> bool: ...

class UserIdentity(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[str]
    method: InstrumentedAttribute[str]
    id_user: InstrumentedAttribute[int]
    user: InstrumentedAttribute[User]
    __table_args__: tuple[Index]

    @classmethod
    def get_user(cls, method: str, external_id: str) -> User | None: ...
    @classmethod
    def create(cls, user: _CurrentUser, method: str, external_id: str) -> None: ...
    @classmethod
    def delete_by_external_id(cls, method: str, external_id: str) -> None: ...
    @classmethod
    def delete_by_user(cls, method: str, user: _CurrentUser) -> None: ...

class DomainOrg(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[int]
    pid: InstrumentedAttribute[str | None]
    name: InstrumentedAttribute[str]
    json: InstrumentedAttribute[Any]
    parent_id: InstrumentedAttribute[int | None]
    parent: InstrumentedAttribute[DomainOrg | None]

    @classmethod
    def create(
        cls, pid: str, name: str, json: dict[str, str] | None = None, parent: DomainOrg | None = None
    ) -> DomainOrg: ...

class DomainCategory(db.Model):
    __tablename__: str
    id: InstrumentedAttribute[int]
    label: InstrumentedAttribute[str | None]

    @classmethod
    def create(cls, label: str) -> DomainCategory: ...
    @classmethod
    def get(cls, label: str) -> DomainCategory | None: ...

class Domain(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[int]
    _domain: InstrumentedAttribute[str]
    tld: InstrumentedAttribute[str]
    status: InstrumentedAttribute[DomainStatus]
    flagged: InstrumentedAttribute[bool]
    flagged_source: InstrumentedAttribute[str]
    org_id: InstrumentedAttribute[int | None]
    org: InstrumentedAttribute[DomainOrg | None]
    category: InstrumentedAttribute[int | None]
    category_name: InstrumentedAttribute[DomainCategory | None]
    num_users: InstrumentedAttribute[int]
    num_active: InstrumentedAttribute[int]
    num_inactive: InstrumentedAttribute[int]
    num_confirmed: InstrumentedAttribute[int]
    num_verified: InstrumentedAttribute[int]
    num_blocked: InstrumentedAttribute[int]

    @classmethod
    def create(
        cls,
        domain: str,
        status: DomainStatus = ...,
        flagged: bool = False,
        flagged_source: str = "",
        org: DomainOrg | None = None,
        category: int | None = None,
    ) -> Domain: ...
    @hybrid_property
    def domain(self) -> InstrumentedAttribute | str | None: ...
    @domain.setter
    def domain(self, value: str) -> None: ...
