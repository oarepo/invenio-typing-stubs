# Written by rpte-stubs. Put changes into stubs.toml, not here. bca146f6b3039f44
from typing import Any

from flask_principal import Identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_vocabularies.contrib.names.services import NamesService

type _JSON = dict[str, Any]

class InternalIDComponent(ServiceComponent):
    field: str
    service: NamesService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
