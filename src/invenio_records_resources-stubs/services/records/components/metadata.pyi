# Written by rpte-stubs. Put changes into stubs.toml, not here. 3f930d8431669f7c
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.service import RecordService

from .base import ServiceComponent as ServiceComponent

type _JSON = dict[str, Any]

class MetadataComponent(ServiceComponent):
    service: RecordService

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
