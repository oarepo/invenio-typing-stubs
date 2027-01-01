# Written by rpte-stubs. Put changes into stubs.toml, not here. cd6443f7609f819b
from collections.abc import Callable

from _typeshed import Incomplete

from .errors import InvalidContentType as InvalidContentType

def require_content_types(
    *allowed_content_types: str,
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
