# Written by rpte-stubs. Put changes into stubs.toml, not here. 4478d47f7c9ba5e1
from .entity_resolvers import EntityResolver, RecordResolver
from .grants import EntityGrant
from .registry import ResolverRegistryBase

__all__ = ("EntityGrant", "EntityResolver", "RecordResolver", "ResolverRegistryBase")
