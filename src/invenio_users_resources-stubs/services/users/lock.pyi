# Written by rpte-stubs. Put changes into stubs.toml, not here. 3befa73607d48e1f
from invenio_cache.lock import CachedMutex
from werkzeug.local import LocalProxy

timeout_default: int

class ModerationMutex(CachedMutex):
    lock_id_prefix: str

    def __init__(self, user_id: int | str) -> None: ...
    def acquire(self, timeout: LocalProxy | None = None) -> bool: ...
