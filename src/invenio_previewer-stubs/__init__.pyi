# Written by rpte-stubs. Put changes into stubs.toml, not here. 15cb203e87f2f338
from .ext import InvenioPreviewer
from .proxies import current_previewer

__version__: str

__all__ = ("__version__", "current_previewer", "InvenioPreviewer")
