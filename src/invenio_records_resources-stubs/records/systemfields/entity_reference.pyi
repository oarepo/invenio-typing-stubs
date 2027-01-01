# Written by rpte-stubs. Put changes into stubs.toml, not here. 63b89e31eda38c71
from collections.abc import Callable, Iterable, Sequence
from functools import partial
from typing import Any, Self, overload

from invenio_accounts.models import User
from invenio_i18n import gettext as _
from invenio_records.systemfields import SystemField as SystemField
from invenio_records_resources.records.api import Record
from invenio_records_resources.references.registry import ResolverRegistryBase

from ...references.entity_resolvers import EntityProxy as EntityProxy

class ReferencedEntityField(SystemField):
    _ref_check: partial[bool]
    _registry: type[ResolverRegistryBase]

    def __init__(
        self,
        key: str | None = None,
        reference_check_func: partial[bool] | None = None,
        resolver_registry: type[ResolverRegistryBase] | None = None,
    ) -> None: ...
    def _check_reference(self, instance: Record, ref_dict: dict[str, str]) -> bool: ...
    def set_obj(self, instance: Record, obj: dict[str, str]) -> None: ...
    def __set__(self, record: Record, value: dict[str, str]) -> None: ...
    def obj(self, instance: Record) -> EntityProxy: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> EntityProxy | Any: ...

class MultiReferenceEntityField(ReferencedEntityField):
    def set_obj(
        self, instance: Record, objs: Iterable[dict[str, str] | EntityProxy | User | Record | str | int | None]
    ) -> None: ...
    def obj(self, instance: Record) -> list[EntityProxy]: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> list[EntityProxy]: ...

def check_allowed_references(
    get_allows_none: Callable[[Record], bool],
    get_allowed_types: Callable[[Record], Sequence[str]],
    request: Record,
    ref_dict: dict[str, str],
) -> bool: ...
