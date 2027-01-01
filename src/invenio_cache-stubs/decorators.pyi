# Written by rpte-stubs. Put changes into stubs.toml, not here. b56032c07264344c
from collections.abc import Callable

from _typeshed import Incomplete

from .proxies import current_cache as current_cache, current_cache_ext as current_cache_ext

def cached_unless_authenticated(
    timeout: int = 50, key_prefix: str = "default"
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
def cached_with_expiration(f: Callable[..., Incomplete]) -> Callable[..., Incomplete]: ...
