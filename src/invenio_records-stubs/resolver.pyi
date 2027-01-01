# Written by rpte-stubs. Put changes into stubs.toml, not here. edc8c35711528db4
from typing import Any

from jsonresolver.contrib.jsonschema import RefResolverBase

class InvenioRefResolver(RefResolverBase):
    def resolve_remote(self, uri: str) -> Any: ...

def urljoin_with_custom_scheme(*args: Any, **kwargs: Any) -> str: ...
