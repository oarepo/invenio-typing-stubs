# Written by rpte-stubs. Put changes into stubs.toml, not here. e6d95bc5d89f291e
from .api import RecordsSearch, RecordsSearchV2, UnPrefixedRecordsSearch, UnPrefixedRecordsSearchV2
from .ext import InvenioSearch
from .proxies import current_search, current_search_client

__version__: str

__all__ = (
    "__version__",
    "InvenioSearch",
    "RecordsSearch",
    "RecordsSearchV2",
    "UnPrefixedRecordsSearch",
    "UnPrefixedRecordsSearchV2",
    "current_search",
    "current_search_client",
)
