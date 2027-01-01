# Written by rpte-stubs. Put changes into stubs.toml, not here. a1c0edee8e8ef371
from .ext import InvenioFilesREST
from .proxies import current_files_rest

__version__: str

__all__ = ("__version__", "current_files_rest", "InvenioFilesREST")
