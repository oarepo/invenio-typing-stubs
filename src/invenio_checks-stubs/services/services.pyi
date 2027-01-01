# Written by rpte-stubs. Put changes into stubs.toml, not here. 2e0e84780aacd479
from typing import Any, NoReturn
from uuid import UUID

from flask_principal import Identity
from invenio_checks.services.results import Item, List
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.records import RecordService
from invenio_records_resources.services.records.config import RecordServiceConfig

type _JSON = dict[str, Any]

class BaseClass(RecordService):
    config: RecordServiceConfig | type[RecordServiceConfig]

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> NoReturn: ...

class CheckConfigService(RecordService):
    config: RecordServiceConfig | type[RecordServiceConfig]

    def read(self, identity: Identity, id_: str | tuple[str, str] | UUID, **kwargs: Any) -> Item: ...
    def search(self, identity: Identity, params: _JSON | None = None, **kwargs: Any) -> List: ...
    def create(self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None, **kwargs: Any) -> Item: ...
    def update(
        self,
        identity: Identity,
        id_: str | tuple[str, str] | UUID,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> Item: ...
    def delete(
        self,
        identity: Identity,
        id_: str | tuple[str, str],
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> bool: ...
