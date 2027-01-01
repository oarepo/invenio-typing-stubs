# Written by rpte-stubs. Put changes into stubs.toml, not here. 24f77a93812d3aec
from typing import Any, Never

from jsonresolver.contrib.jsonschema import RefResolverBase

class InvenioRefResolver(RefResolverBase):
    def resolve_remote(self, uri: str) -> Never: ...

def urljoin_with_custom_scheme(*args: Any, **kwargs: Any) -> str: ...
