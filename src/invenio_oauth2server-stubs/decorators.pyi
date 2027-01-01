# Written by rpte-stubs. Put changes into stubs.toml, not here. e5680a827c6ee8d2
from collections.abc import Callable

from _typeshed import Incomplete

from .provider import oauth2 as oauth2
from .proxies import current_oauth2server as current_oauth2server

def require_api_auth(
    allow_anonymous: bool = False,
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
def require_oauth_scopes(*scopes: str) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...
