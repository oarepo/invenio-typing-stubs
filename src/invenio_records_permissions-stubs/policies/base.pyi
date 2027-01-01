# Written by rpte-stubs. Put changes into stubs.toml, not here. 349a483e7e716632
from typing import Any

from flask_principal import Need
from invenio_access import Permission
from invenio_records_permissions.generators import Generator, SameAs
from opensearch_dsl.query import Query

type _Permission = list[Generator] | SameAs

class BasePermissionPolicy(Permission):
    can_search: _Permission
    can_create: _Permission
    can_read: _Permission
    can_update: _Permission
    can_delete: _Permission
    action: str
    over: dict[str, Any]

    def __init__(self, action: str, **over: Any) -> None: ...
    @property
    def generators(self) -> SameAs | list[Generator]: ...
    @property
    def needs(self) -> set[Need | tuple]: ...
    @property
    def excludes(self) -> set[Need | tuple]: ...
    def _query_filters_superuser(
        self, filters: list[list[Query] | Query | None]
    ) -> list[list[Query] | Query | None]: ...
    @property
    def query_filters(self) -> list[Query]: ...
