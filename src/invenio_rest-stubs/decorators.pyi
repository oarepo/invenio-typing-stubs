# Written by rpte-stubs. Put changes into stubs.toml, not here. 078e9b1c5ecc3854
from collections.abc import Callable

from _typeshed import Incomplete

def require_content_types(
    *allowed_content_types: str,
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
