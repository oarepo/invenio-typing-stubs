# Written by rpte-stubs. Put changes into stubs.toml, not here. 96601fa7e6cd6c36
from collections.abc import Iterator
from typing import Any, Protocol, type_check_only

from invenio_access import Permission as Permission
from invenio_access.permissions import superuser_access as superuser_access
from invenio_records_permissions.generators import Generator
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

from ..generators import Disable as Disable

@type_check_only
class _Generators(Protocol):
    def __iter__(self) -> Iterator[Generator]: ...
    def __add__(self, other: Any, /) -> Any: ...

class BasePermissionPolicy(Permission):
    can_search: _Generators
    can_create: _Generators
    can_read: _Generators
    can_update: _Generators
    can_delete: _Generators
    action: str
    over: dict[str, Any]

    def __init__(self, action: str, **over: Any) -> None: ...
    @property
    def generators(self) -> _Generators: ...
    @property
    def needs(self) -> set[Any]: ...
    @property
    def excludes(self) -> set[Any]: ...
    def _query_filters_superuser(
        self, filters: list[list[Query] | Query | None]
    ) -> list[list[Query] | Query | None]: ...
    @property
    def query_filters(self) -> list[Query]: ...
