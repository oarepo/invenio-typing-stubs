# Written by rpte-stubs. Put changes into stubs.toml, not here. a6249d3a8424916f
from collections.abc import Collection
from typing import Any

from flask_principal import Identity
from invenio_records_permissions.generators import ConditionalGenerator as ConditionalGenerator, Generator as Generator
from invenio_records_resources.references import EntityGrant as EntityGrant
from invenio_requests.customizations.event_types import LogEventType as LogEventType
from invenio_requests.proxies import current_requests as current_requests
from invenio_requests.records.api import Request, RequestEvent
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

type _Needs = Collection[Any]

class Status(Generator):
    _statuses: list[str]
    _generators: list[Generator]

    def __init__(self, statuses: list[str], generators: list[Generator]) -> None: ...
    def needs(self, request: Request | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...

class EntityNeedsGenerator(Generator):
    entity_field: str | None
    grants_field: str

    def __init__(self) -> None: ...
    def needs(self, request: Request | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class Creator(EntityNeedsGenerator):
    entity_field: str

class Receiver(EntityNeedsGenerator):
    entity_field: str

class Topic(EntityNeedsGenerator):
    entity_field: str

    def needs(self, request: Request | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class Reviewers(EntityNeedsGenerator):
    entity_field: str

    def _reviewers_enabled(self) -> bool: ...
    def needs(self, request: Request | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class Commenter(Generator):
    def needs(self, event: RequestEvent | None = None, request: Request | None = None, **kwargs: Any) -> _Needs: ...
    def query_filter(self, identity: Identity | None = None, **kwargs: Any) -> Query | None: ...

class IfLocked(ConditionalGenerator):
    def _condition(self, request: Request | None = None, **kwargs: Any) -> bool: ...
