# Written by rpte-stubs. Put changes into stubs.toml, not here. 9c26b00be88fe690
from collections.abc import Iterator

from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_records_resources.references.registry import ResolverRegistryBase as ResolverRegistryBase

from ..proxies import current_requests as current_requests

class ResolverRegistry(ResolverRegistryBase):
    @classmethod
    def get_registered_resolvers(cls) -> Iterator[EntityResolver]: ...
