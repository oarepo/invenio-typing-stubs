# Written by rpte-stubs. Put changes into stubs.toml, not here. 64c1814473ebc659
from invenio_cache.lock import CachedMutex as CachedMutex

timeout_default: int

class ModerationMutex(CachedMutex):
    lock_id_prefix: str

    def __init__(self, user_id: int | str) -> None: ...
    def acquire(self, timeout: int | None = None) -> bool: ...
