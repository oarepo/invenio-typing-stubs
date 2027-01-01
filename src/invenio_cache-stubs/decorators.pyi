# Written by rpte-stubs. Put changes into stubs.toml, not here. c1137685fa0b5cc6
from collections.abc import Callable

from _typeshed import Incomplete

def cached_unless_authenticated(
    timeout: int = 50, key_prefix: str = "default"
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
def cached_with_expiration(f: Callable[..., Incomplete]) -> Callable[..., Incomplete]: ...
