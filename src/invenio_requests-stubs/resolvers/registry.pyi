# Written by rpte-stubs. Put changes into stubs.toml, not here. b9818a2e05236084
from collections.abc import Generator

from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_records_resources.references.registry import ResolverRegistryBase

class ResolverRegistry(ResolverRegistryBase):
    @classmethod
    def get_registered_resolvers(cls) -> Generator[EntityResolver, None, None]: ...
