# Written by rpte-stubs. Put changes into stubs.toml, not here. 1da2f7e53442f7b0
from .ext import InvenioRecordsREST
from .proxies import current_records_rest

__version__: str

__all__ = ("__version__", "current_records_rest", "InvenioRecordsREST")
