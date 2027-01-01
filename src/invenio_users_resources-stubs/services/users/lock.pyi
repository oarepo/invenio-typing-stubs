# Written by rpte-stubs. Put changes into stubs.toml, not here. c921ee7510f13884
from _typeshed import Incomplete
from invenio_cache.lock import CachedMutex as CachedMutex

timeout_default: int

class ModerationMutex(CachedMutex):
    lock_id_prefix: str

    def __init__(self, user_id: int | str) -> None: ...
    def acquire(self, timeout: Incomplete | None = None) -> bool: ...
