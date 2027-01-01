# Written by rpte-stubs. Put changes into stubs.toml, not here. 9758f83118437a9e
from abc import abstractmethod
from collections.abc import Collection, Iterable
from typing import Any

from flask_principal import Identity, Need
from invenio_access import (
    ActionRoles as ActionRoles,
    ActionUsers as ActionUsers,
    Permission as Permission,
    any_user as any_user,
    superuser_access as superuser_access,
)
from invenio_access.models import Role as Role
from invenio_access.permissions import system_process as system_process
from invenio_access.utils import get_identity as get_identity
from invenio_db import db as db
from invenio_records.dictutils import dict_lookup as dict_lookup
from invenio_records_permissions.generators import (
    ConditionalGenerator as ConditionalGenerator,
    Generator as Generator,
    UserNeed as UserNeed,
)
from invenio_search.engine import dsl as dsl
from invenio_users_resources.records.api import BaseAggregate, GroupAggregate, UserAggregate
from opensearch_dsl.query import Query

type _Branch = Iterable[Generator]
type _Needs = Collection[Any]

class IfPublic(ConditionalGenerator):
    _field_name: str

    def __init__(self, field_name: str, then_: _Branch, else_: _Branch, **kwargs: Any) -> None: ...
    def _condition(self, record: UserAggregate | None = None, **kwargs: Any) -> bool: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...

class IfPublicEmail(IfPublic):
    def __init__(self, then_: _Branch, else_: _Branch) -> None: ...

class IfPublicUser(IfPublic):
    def __init__(self, then_: _Branch, else_: _Branch) -> None: ...

class Self(Generator):
    def needs(self, record: Any | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class PreventSelf(Generator):
    def excludes(self, record: Any | None = None, actor_id: int | str | None = None, **kwargs: Any) -> _Needs: ...

class IfGroupNotManaged(ConditionalGenerator):
    _field_name: str

    def __init__(self, then_: _Branch, else_: _Branch, **kwargs: Any) -> None: ...
    def _condition(self, record: GroupAggregate | None, **kwargs: Any) -> bool: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...

class GroupsEnabled(Generator):
    need_groups_enabled_types: tuple[str]

    def __init__(self, *need_groups_enabled_types: str) -> None: ...
    def excludes(self, member_types: set[str] | None = None, **kwargs: Any) -> _Needs: ...

class DenyAll(Generator):
    def excludes(self, **kwargs: Any) -> _Needs: ...

class ProtectedGroupIdentifiers(Generator):
    def _is_protected(self, record: dict[str, str] | GroupAggregate, **kwargs: Any) -> bool: ...
    def excludes(self, record: Any | None = None, identity: Identity | None = None, **kwargs: Any) -> _Needs: ...

class AdministrationAction(Generator):
    action: Need

    def __init__(self, action: Need) -> None: ...
    @abstractmethod
    def _records_to_exclude(self) -> Any: ...
    def needs(self, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class AdministrationUserAction(AdministrationAction):
    def _records_to_exclude(self) -> list[int]: ...

class AdministrationGroupAction(AdministrationAction):
    def _records_to_exclude(self) -> list[str]: ...

class IfSuperAdmin(ConditionalGenerator):
    def _is_user_superadmin(self, identity: Identity) -> bool: ...
    def _is_role_superadmin(self, record: GroupAggregate) -> bool: ...
    def _is_record_superadmin(self, record: BaseAggregate) -> bool: ...
    def _condition(
        self, record: BaseAggregate | None = None, identity: Identity | None = None, **kwargs: Any
    ) -> bool: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...
