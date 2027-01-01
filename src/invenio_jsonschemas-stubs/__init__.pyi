# Written by rpte-stubs. Put changes into stubs.toml, not here. 502007ea46083451
from .ext import InvenioJSONSchemas, InvenioJSONSchemasAPI, InvenioJSONSchemasUI
from .proxies import current_jsonschemas

__version__: str

__all__ = ("__version__", "InvenioJSONSchemas", "InvenioJSONSchemasUI", "InvenioJSONSchemasAPI", "current_jsonschemas")
