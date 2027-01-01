# Written by rpte-stubs. Put changes into stubs.toml, not here. c1fc2099aa3066da
from collections import namedtuple
from datetime import datetime
from ipaddress import IPv4Address
from typing import Any, Self, overload
from uuid import UUID

from flask_sqlalchemy.model import Model
from invenio_access import ActionRoles as ActionRoles, superuser_access as superuser_access
from invenio_accounts.models import Domain as Domain, Role, User as User
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_db import db as db
from invenio_i18n import gettext as _
from invenio_records.api import Record as _Record
from invenio_records.dumpers import SearchDumper as SearchDumper, SearchDumperExt as SearchDumperExt
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records.systemfields import ModelField as ModelField
from invenio_records_resources.records.api import Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField
from jsonschema._format import FormatChecker
from jsonschema.protocols import Validator

from .dumpers import EmailFieldDumperExt as EmailFieldDumperExt
from .models import (
    DomainAggregateModel as DomainAggregateModel,
    GroupAggregateModel as GroupAggregateModel,
    UserAggregateModel as UserAggregateModel,
)
from .systemfields import (
    AccountStatusField as AccountStatusField,
    AccountVisibilityField as AccountVisibilityField,
    DomainCategoryNameField as DomainCategoryNameField,
    DomainField as DomainField,
    DomainOrgField as DomainOrgField,
    DomainStatusNameField as DomainStatusNameField,
    IsNotNoneField as IsNotNoneField,
    UserIdentitiesField as UserIdentitiesField,
    UserRolesField as UserRolesField,
)

type _JSON = dict[str, Any]

EmulatedPID = namedtuple("EmulatedPID", ["pid_value"])

class AggregatePID:
    _pid_field: str

    def __init__(self, pid_field: str) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> GetRecordResolver: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> EmulatedPID: ...

class GetRecordResolver(object):
    _record_cls: type[DomainAggregate]

    def __init__(self, record_cls: type[DomainAggregate]) -> None: ...
    def resolve(self, pid_value: str) -> DomainAggregate: ...

class BaseAggregate(Record):
    metadata: None
    model: Any

    def __getitem__(self, name: str) -> bool | datetime | dict[str, Any] | int | IPv4Address | str | None: ...
    def __repr__(self) -> str: ...
    def __unicode__(self) -> str: ...
    @classmethod
    def from_model(cls, sa_model: Model) -> Self: ...
    def _validate(self, *args: Any, **kwargs: Any) -> None: ...
    def commit(self) -> Self: ...

def _validate_user_data(user_data: dict[str, str]) -> None: ...
def _validate_group_data(data: dict[str, str | None]) -> None: ...

class UserAggregate(BaseAggregate):
    model_cls: type[Any]
    dumper: SearchDumper
    index: IndexField
    id: ModelField
    active: ModelField
    username: ModelField
    email: ModelField
    domain: ModelField
    profile: ModelField
    preferences: ModelField
    confirmed_at: ModelField
    verified_at: ModelField
    blocked_at: ModelField
    current_login_at: ModelField
    last_login_at: ModelField
    last_login_ip: ModelField
    current_login_ip: ModelField
    login_count: ModelField
    confirmed: IsNotNoneField
    verified: IsNotNoneField
    blocked: IsNotNoneField
    status: AccountStatusField
    visibility: AccountVisibilityField
    domaininfo: DomainField
    identities: UserIdentitiesField
    roles: UserRolesField

    @property
    def avatar_chars(self) -> str: ...
    @property
    def avatar_color(self) -> str: ...
    @classmethod
    def create(
        cls,
        data: dict[str, str],
        id_: UUID | None = None,
        validator: type[Validator] | None = None,
        format_checker: FormatChecker | None = None,
        **kwargs: Any,
    ) -> UserAggregate: ...
    def verify(self) -> bool: ...
    def block(self) -> bool: ...
    def activate(self) -> bool: ...
    def deactivate(self) -> bool: ...
    def get_groups(self) -> list[Role]: ...
    def group_ids(self) -> list[str]: ...
    def add_group(self, group_id: str) -> Self: ...
    def remove_group(self, group_id: str) -> Self: ...
    def _resolve_groups_to_roles(self, group_ids: list[str] | set[str]) -> list[Role]: ...
    def resolve_group_ids(self, group_ids: list[str], require: bool = False) -> list[str]: ...
    def add_groups(self, group_ids: list[str] | set[str]) -> dict[str, list[str]]: ...
    def remove_groups(self, group_ids: list[str] | set[str]) -> dict[str, list[str]]: ...
    def set_groups(self, group_ids: list[str]) -> dict[str, list[str]]: ...
    @classmethod
    def get_record(cls, id_: int | str) -> UserAggregate: ...
    @classmethod
    def get_record_by_email(cls, email: str) -> UserAggregate: ...

class GroupAggregate(BaseAggregate):
    model_cls: type[Any]
    dumper: SearchDumper
    index: IndexField
    id: ModelField
    name: ModelField
    description: ModelField
    is_managed: ModelField

    @property
    def avatar_chars(self) -> str: ...
    @property
    def avatar_color(self) -> str: ...
    @property
    def revision_id(self) -> int: ...
    @classmethod
    def superadmin_group_ids(cls) -> set[str]: ...
    @classmethod
    def available_groups(cls, exclude_group_ids: set[str] | None = None) -> list[Role]: ...
    @classmethod
    def get_record(cls, id_: str) -> GroupAggregate: ...
    @classmethod
    def get_record_by_name(cls, name: str) -> GroupAggregate | None: ...
    @classmethod
    def create(cls, data: dict[str, str]) -> GroupAggregate: ...
    def update(self, data: dict[str, str], id_: str) -> GroupAggregate: ...
    def delete(self) -> None: ...

class OrgNameDumperExt(SearchDumperExt):
    def dump(self, record: _Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[_Record]) -> None: ...

class DomainAggregate(BaseAggregate):
    model_cls: type[Any]
    dumper: SearchDumper
    index: IndexField
    pid: AggregatePID
    id: ModelField
    domain: ModelField
    tld: ModelField
    status: ModelField
    status_name: DomainStatusNameField
    flagged: ModelField
    flagged_source: ModelField
    category: ModelField
    category_name: DomainCategoryNameField
    org_id: ModelField
    org: DomainOrgField
    num_users: ModelField
    num_active: ModelField
    num_inactive: ModelField
    num_confirmed: ModelField
    num_verified: ModelField
    num_blocked: ModelField

    @classmethod
    def get_record(cls, id_: str) -> DomainAggregate: ...
    @classmethod
    def create(cls, data: dict[str, Any], id_: UUID | None = None, **kwargs: Any) -> DomainAggregate: ...
    def delete(self, force: bool = True) -> None: ...
