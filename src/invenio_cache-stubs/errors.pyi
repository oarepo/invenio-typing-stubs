# Written by rpte-stubs. Put changes into stubs.toml, not here. d5bc342c734bbc21
from invenio_cache.lock import CachedMutex

class LockError(Exception):
    _description: str
    lock: CachedMutex

    def __init__(self, lock: CachedMutex, message: str = "") -> None: ...
    def __str__(self) -> str: ...

class LockedError(LockError):
    _description: str

class LockReleaseFailed(LockError):
    _description: str

class LockAcquireFailed(LockError):
    _description: str

class LockRenewPermissionDenied(LockError):
    _description: str
