# Written by rpte-stubs. Put changes into stubs.toml, not here. d1142ab7cf4ff7b9
from .ext import InvenioPIDStore
from .proxies import current_pidstore

__version__: str

__all__ = ("InvenioPIDStore", "__version__", "current_pidstore")
