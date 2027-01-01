# Written by rpte-stubs. Put changes into stubs.toml, not here. 36d725c7ece58a37
from typing import Any

from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.service import RecordService

from ...uow import ChangeNotificationOp as ChangeNotificationOp
from .base import ServiceComponent as ServiceComponent

type _JSON = dict[str, Any]

class RelationsComponent(ServiceComponent):
    service: RecordService

    def read(self, identity: Identity, record: Record | None = None, **kwargs: Any) -> None: ...

class ChangeNotificationsComponent(ServiceComponent):
    service: RecordService

    def update(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Record | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> None: ...
