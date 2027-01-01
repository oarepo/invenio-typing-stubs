# Written by rpte-stubs. Put changes into stubs.toml, not here. 7474592214bf4f97
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.service import RecordService

from .base import ServiceComponent

type _JSON = dict[str, Any]

class DataComponent(ServiceComponent):
    service: RecordService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Record | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
