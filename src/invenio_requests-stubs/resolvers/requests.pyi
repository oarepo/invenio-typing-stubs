# Written by rpte-stubs. Put changes into stubs.toml, not here. 18abb6c28fccc66f
from invenio_records_resources.references.entity_resolvers import RecordResolver

from ..records.api import Request, RequestEvent

class RequestResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: Request) -> dict[str, str]: ...

class RequestEventResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: RequestEvent) -> dict[str, str]: ...
