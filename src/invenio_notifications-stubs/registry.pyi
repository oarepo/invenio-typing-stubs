# Written by rpte-stubs. Put changes into stubs.toml, not here. 52974c661d6598d8
from collections.abc import Iterator

from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_records_resources.references.registry import ResolverRegistryBase

class EntityResolverRegistry(ResolverRegistryBase):
    @classmethod
    def get_registered_resolvers(cls) -> Iterator[EntityResolver]: ...
