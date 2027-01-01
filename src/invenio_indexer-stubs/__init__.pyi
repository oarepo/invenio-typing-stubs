# Written by rpte-stubs. Put changes into stubs.toml, not here. 307105fc80cd5dfc
from .ext import InvenioIndexer
from .proxies import current_record_to_index

__version__: str

__all__ = ("__version__", "InvenioIndexer", "current_record_to_index")
