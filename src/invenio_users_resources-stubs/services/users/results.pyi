# Written by rpte-stubs. Put changes into stubs.toml, not here. cda477d83ba0fb61
from collections.abc import Iterator
from typing import Any, Literal, overload

from flask_principal import Identity
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_users_resources.records.api import UserAggregate
from invenio_users_resources.services.users.service import UsersService

type _JSON = dict[str, Any]
type _TextKeys = Literal["id", "created", "updated"]

def _role_names(user: UserAggregate) -> list[str]: ...
def _can_manage_groups(identity: Identity, service: UsersService) -> bool: ...
def _apply_roles(payload: dict[str, Any], roles: list[str], has_permission: bool) -> dict[str, Any]: ...

class UserItem(RecordItem):
    _data: dict[str, Any] | None
    _identity: Identity
    _user: UserAggregate
    _service: UsersService
    _links_tpl: LinksTemplate
    _schema: ServiceSchemaWrapper
    _record: Any

    def __init__(
        self,
        service: UsersService,
        identity: Identity,
        user: UserAggregate,
        errors: list[dict[str, Any]] | None = None,
        links_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    @overload
    def __getitem__(self, key: _TextKeys) -> str: ...
    @overload
    def __getitem__(self, key: Literal["links"]) -> _JSON: ...
    @overload
    def __getitem__(self, key: Literal["revision_id"]) -> int: ...
    @overload
    def __getitem__(self, key: str) -> Any: ...
    @property
    def links(self) -> dict[str, str]: ...
    @property
    def _obj(self) -> UserAggregate: ...
    @property
    def data(self) -> _JSON: ...
    @property
    def errors(self) -> list[_JSON]: ...
    def to_dict(self) -> _JSON: ...

class UserList(RecordList):
    @property
    def hits(self) -> Iterator[_JSON]: ...
    def to_dict(self) -> _JSON: ...
