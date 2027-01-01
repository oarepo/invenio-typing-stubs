# Written by rpte-stubs. Put changes into stubs.toml, not here. d00d425b279c7732
from .ext import InvenioOAIServer
from .proxies import current_oaiserver

__version__: str

__all__ = ("__version__", "InvenioOAIServer", "current_oaiserver")
