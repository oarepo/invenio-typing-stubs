# Written by rpte-stubs. Put changes into stubs.toml, not here. 1fd87f96c1f1676e
from typing import Any

from flask_principal import Identity
from invenio_access import Permission as Permission, superuser_access as superuser_access
from invenio_access.permissions import system_process as system_process
from invenio_accounts.models import User as User
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_accounts.utils import default_reset_password_link_func as default_reset_password_link_func
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_records_resources.resources.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services import RecordService as RecordService
from invenio_records_resources.services.uow import (
    RecordCommitOp as RecordCommitOp,
    TaskOp as TaskOp,
    unit_of_work as unit_of_work,
)
from invenio_search.engine import dsl as dsl
from invenio_users_resources.services.results import AvatarResult as AvatarResult
from invenio_users_resources.services.schemas import GroupSchema as GroupSchema
from invenio_users_resources.services.users.config import UsersServiceConfig
from invenio_users_resources.services.users.results import UserItem, UserList
from invenio_users_resources.services.users.tasks import (
    execute_moderation_actions as execute_moderation_actions,
    execute_reset_password_email as execute_reset_password_email,
)
from opensearch_dsl.query import Query

from ...records.api import GroupAggregate as GroupAggregate, UserAggregate as UserAggregate
from .lock import ModerationMutex as ModerationMutex

type _JSON = dict[str, Any]

class UsersService(RecordService):
    config: UsersServiceConfig  # type: ignore

    @property
    def user_cls(self) -> type[UserAggregate]: ...
    def create(
        self, identity: Identity, data: _JSON, raise_errors: bool = True, uow: UnitOfWork | None = None
    ) -> UserItem: ...
    def _generate_password(self, length: int = 12) -> str: ...
    def _create_user(self, user_info: dict) -> UserAggregate: ...
    def search(
        self, identity: Identity, params: _JSON | None = None, search_preference: str | None = None, **kwargs: Any
    ) -> UserList: ...
    def search_all(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        extra_filters: Query | None = None,
        **kwargs: Any,
    ) -> UserList: ...
    def read(self, identity: Identity, id_: str | None = None, email: str | None = None) -> UserItem: ...
    def read_avatar(self, identity: Identity, id_: str) -> AvatarResult: ...
    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
    def _check_permission(self, identity: Identity, permission_type: str, user: UserAggregate) -> None: ...
    def _get_user_or_deny(self, id_: str) -> UserAggregate: ...
    def _can_manage_superadmin_roles(self, identity: Identity) -> bool: ...
    def _resolve_mutable_group_ids(
        self, identity: Identity, user: UserAggregate, group_ids: list[str], require: bool = False
    ) -> list[str]: ...
    def _deny_superadmin_group_mutation(self, identity: Identity, group_ids: list[str] | set[str]) -> None: ...
    def _log_groups_update(self, identity: Identity, user: UserAggregate, result: dict[str, list[str]]) -> None: ...
    def get_groups(self, identity: Identity, id_: str) -> dict[str, Any]: ...
    def add_group(
        self, identity: Identity, id_: str, group_id: str, uow: UnitOfWork | None = None
    ) -> dict[str, list[str]]: ...
    def remove_group(
        self, identity: Identity, id_: str, group_id: str, uow: UnitOfWork | None = None
    ) -> dict[str, list[str]]: ...
    def set_groups(
        self, identity: Identity, id_: str, group_ids: list[str], uow: UnitOfWork | None = None
    ) -> dict[str, list[str]]: ...
    def add_groups(
        self, identity: Identity, id_: str, group_ids: list[str], uow: UnitOfWork | None = None
    ) -> dict[str, list[str]]: ...
    def remove_groups(
        self, identity: Identity, id_: str, group_ids: list[str], uow: UnitOfWork | None = None
    ) -> dict[str, list[str]]: ...
    def block(
        self, identity: Identity, id_: int | str, uow: UnitOfWork | None = None, data: _JSON | None = None
    ) -> bool: ...
    def restore(self, identity: Identity, id_: int | str, uow: UnitOfWork | None = None) -> bool: ...
    def approve(self, identity: Identity, id_: int | str, uow: UnitOfWork | None = None) -> bool: ...
    def deactivate(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> bool: ...
    def activate(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> bool: ...
    def can_impersonate(self, identity: Identity, id_: str) -> User: ...
