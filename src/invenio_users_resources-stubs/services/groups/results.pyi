# Written by rpte-stubs. Put changes into stubs.toml, not here. 9ae018d41aeae1d9
from collections.abc import Generator
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.results import RecordItem, RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_users_resources.records.api import GroupAggregate
from invenio_users_resources.services.groups.service import GroupsService

type _JSON = dict[str, Any]

class GroupItem(RecordItem):
    _data: dict[str, Any] | None
    _identity: Identity
    _group: GroupAggregate
    _service: GroupsService
    _links_tpl: LinksTemplate
    _schema: ServiceSchemaWrapper
    _record: Any

    def __init__(
        self,
        service: GroupsService,
        identity: Identity,
        group: GroupAggregate,
        errors: list[dict[str, Any]] | None = None,
        links_tpl: LinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def id(self) -> str: ...
    def __getitem__(self, key: str) -> str: ...
    @property
    def links(self) -> dict[str, str]: ...
    @property
    def _obj(self) -> GroupAggregate: ...
    @property
    def data(self) -> _JSON: ...
    @property
    def errors(self) -> list[_JSON]: ...
    def to_dict(self) -> _JSON: ...

class GroupList(RecordList):
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...
    def to_dict(self) -> _JSON: ...
