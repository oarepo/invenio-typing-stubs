# Written by rpte-stubs. Put changes into stubs.toml, not here. 254087f5eb1bb05f
from typing import Any

from flask_principal import Identity
from invenio_checks.services.results import Item, List
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.records import RecordService as RecordService
from invenio_records_resources.services.records.config import RecordServiceConfig

type _JSON = dict[str, Any]

class BaseClass(RecordService):
    config: RecordServiceConfig | type[RecordServiceConfig]

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> Any: ...

class CheckConfigService(RecordService):
    config: RecordServiceConfig | type[RecordServiceConfig]

    def read(self, identity: Identity, id_: Any, **kwargs: Any) -> Item: ...
    def search(self, identity: Identity, params: _JSON | None = None, **kwargs: Any) -> List: ...
    def create(self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None, **kwargs: Any) -> Item: ...
    def update(
        self,
        identity: Identity,
        id_: Any,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> Item: ...
    def delete(
        self, identity: Identity, id_: Any, revision_id: int | None = None, uow: UnitOfWork | None = None, **kwargs: Any
    ) -> bool: ...
