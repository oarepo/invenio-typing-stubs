# Written by rpte-stubs. Put changes into stubs.toml, not here. b9625590cabca3f9
from collections.abc import Collection
from typing import Any

from flask_principal import Identity
from invenio_records_permissions.generators import ConditionalGenerator, Generator
from invenio_requests.records.api import Request, RequestEvent
from opensearch_dsl.query import Query

type _Needs = Collection[tuple[Any, ...]]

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
