# Written by rpte-stubs. Put changes into stubs.toml, not here. 604f1c9102e9a108
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import RecordService
from invenio_users_resources.services.groups.config import GroupsServiceConfig
from invenio_users_resources.services.groups.results import GroupItem

from ..results import AvatarResult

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
