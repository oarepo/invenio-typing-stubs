# Written by rpte-stubs. Put changes into stubs.toml, not here. fd562afb61d97b0c
from .bccache import BytecodeCache
from .decorators import cached_unless_authenticated
from .ext import InvenioCache
from .proxies import current_cache, current_cache_ext

__version__: str

__all__ = (
    "__version__",
    "cached_unless_authenticated",
    "current_cache_ext",
    "current_cache",
    "BytecodeCache",
    "InvenioCache",
)
