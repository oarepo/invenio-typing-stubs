# Written by rpte-stubs. Put changes into stubs.toml, not here. d5f65430d3c4ddc9
from collections.abc import Callable

from _typeshed import Incomplete

def require_api_auth(
    allow_anonymous: bool = False,
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
def require_oauth_scopes(*scopes: str) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
