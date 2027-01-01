# Written by rpte-stubs. Put changes into stubs.toml, not here. 40ce3434a9b5c23c
from .ext import InvenioStats
from .proxies import current_stats

__version__: str

__all__ = ("__version__", "current_stats", "InvenioStats")
