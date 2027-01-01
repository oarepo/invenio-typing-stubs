# Written by rpte-stubs. Put changes into stubs.toml, not here. 2d28ef3590c61fc0
from .ext import InvenioQueues
from .proxies import current_queues

__version__: str

__all__ = ("__version__", "current_queues", "InvenioQueues")
