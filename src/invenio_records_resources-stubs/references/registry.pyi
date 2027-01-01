# Written by rpte-stubs. Put changes into stubs.toml, not here. a782a5f1072166a5
from abc import ABC, abstractmethod
from collections.abc import Iterator
from typing import Any, Literal, overload

from flask_principal import Identity, Need
from invenio_access.permissions import system_identity as system_identity, system_user_id as system_user_id
from invenio_accounts.models import User
from invenio_records_resources.records.api import Record
from invenio_records_resources.references.entity_resolvers.base import EntityProxy, EntityResolver

class ResolverRegistryBase(ABC):
    @classmethod
    @abstractmethod
    def get_registered_resolvers(cls) -> Iterator[EntityResolver]: ...
    @overload
    @classmethod
    def resolve_entity_proxy(cls, reference_dict: dict[str, str], raise_: Literal[True]) -> EntityProxy: ...
    @overload
    @classmethod
    def resolve_entity_proxy(cls, reference_dict: dict[str, str], raise_: bool = False) -> EntityProxy | None: ...
    @classmethod
    def resolve_entity(cls, reference_dict: dict[str, str], raise_: bool = False) -> dict[str, Any] | str: ...
    @classmethod
    def resolve_need(
        cls, reference_dict: dict[str, str], raise_: bool = False, ctx: dict[str, str | list[str]] | None = None
    ) -> list[Need | tuple] | set[Need | tuple] | None: ...
    @classmethod
    def reference_entity(
        cls, entity: dict[str, str] | int | User | Record | str, raise_: bool = False
    ) -> dict[str, str] | None: ...
    @classmethod
    def reference_identity(cls, identity: Identity, raise_: bool = False) -> dict[str, str]: ...
