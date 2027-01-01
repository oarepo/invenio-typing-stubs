# Written by rpte-stubs. Put changes into stubs.toml, not here. 74d95b2f5568214a
from collections.abc import Collection
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_records_resources.records.api import Record
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys
from invenio_records_resources.services.records.results import RecordItem
from invenio_records_resources.services.records.service import RecordService

from .base import EntityProxy as EntityProxy, EntityResolver as EntityResolver

type _NeedsContext = _NeedsKeys | dict[str, Any]

class ServiceResultProxy(EntityProxy):
    service: RecordService

    def __init__(self, resolver: ServiceResultResolver, ref_dict: dict[str, str], service: RecordService) -> None: ...
    def _resolve(self) -> Any: ...
    def get_needs(self, ctx: _NeedsContext | None = None) -> Collection[Any]: ...
    def pick_resolved_fields(self, identity: Identity, resolved_dict: dict[str, Any]) -> dict[str, Any]: ...

class ServiceResultResolver(EntityResolver):
    type_key: str
    proxy_cls: type[ServiceResultProxy]

    def __init__(
        self,
        service_id: str,
        type_key: str,
        proxy_cls: type[ServiceResultProxy] = ...,
        item_cls: type[RecordItem] | None = None,
        record_cls: type[Record] | None = None,
    ) -> None: ...
    @property
    def item_cls(self) -> type[RecordItem]: ...
    @property
    def record_cls(self) -> type[Record]: ...
    def matches_entity(self, entity: dict[str, str] | Record) -> bool: ...
    def _reference_entity(self, entity: Any) -> dict[str, str]: ...
    def matches_reference_dict(self, ref_dict: dict[str, str] | Record) -> bool: ...
    def _get_entity_proxy(self, ref_dict: dict[str, str]) -> ServiceResultProxy: ...
