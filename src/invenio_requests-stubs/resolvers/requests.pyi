# Written by rpte-stubs. Put changes into stubs.toml, not here. 97a7e061d803c7af
from typing import Any

from invenio_records_resources.references.entity_resolvers import (
    RecordPKProxy as RecordPKProxy,
    RecordResolver as RecordResolver,
)

from ..records.api import Request as Request, RequestEvent as RequestEvent
from ..services import (
    RequestEventsServiceConfig as RequestEventsServiceConfig,
    RequestsServiceConfig as RequestsServiceConfig,
)

class RequestResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: Any) -> dict[str, str]: ...

class RequestEventResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: Any) -> dict[str, str]: ...
