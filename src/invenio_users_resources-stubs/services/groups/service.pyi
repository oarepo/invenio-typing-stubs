# Written by rpte-stubs. Put changes into stubs.toml, not here. 6177d6f723207155
from typing import Any

from flask_principal import Identity
from invenio_accounts.models import Role as Role
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_records_resources.resources.errors import PermissionDeniedError as PermissionDeniedError
from invenio_records_resources.services import RecordService as RecordService
from invenio_records_resources.services.uow import (
    RecordCommitOp as RecordCommitOp,
    RecordIndexDeleteOp as RecordIndexDeleteOp,
    unit_of_work as unit_of_work,
)
from invenio_users_resources.services.groups.config import GroupsServiceConfig
from invenio_users_resources.services.groups.results import GroupItem

from ...records.api import GroupAggregate as GroupAggregate
from ...resources.groups.errors import GroupValidationError as GroupValidationError
from ..results import AvatarResult as AvatarResult

type _JSON = dict[str, Any]

class GroupsService(RecordService):
    config: GroupsServiceConfig  # type: ignore

    def create(
        self, identity: Identity, data: _JSON, raise_errors: bool = True, uow: UnitOfWork | None = None
    ) -> GroupItem: ...
    def read(self, identity: Identity, id_: str) -> GroupItem: ...
    def update(
        self, identity: Identity, id_: str, data: _JSON, raise_errors: bool = True, uow: UnitOfWork | None = None
    ) -> GroupItem: ...
    def delete(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> bool: ...
    def read_avatar(self, identity: Identity, id_: str) -> AvatarResult: ...
    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
