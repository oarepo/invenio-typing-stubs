# Written by rpte-stubs. Put changes into stubs.toml, not here. 7448cc43f26cbda4
from collections.abc import Iterator

from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_records_resources.references.registry import ResolverRegistryBase as ResolverRegistryBase

from .proxies import current_notifications as current_notifications

class EntityResolverRegistry(ResolverRegistryBase):
    @classmethod
    def get_registered_resolvers(cls) -> Iterator[EntityResolver]: ...
