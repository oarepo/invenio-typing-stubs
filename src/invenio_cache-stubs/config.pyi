# Written by rpte-stubs. Put changes into stubs.toml, not here. 84319914d0b9cccf
from collections.abc import Callable

CACHE_KEY_PREFIX: str
CACHE_TYPE: str
CACHE_REDIS_URL: str
CACHE_IS_AUTHENTICATED_CALLBACK: str | Callable[[], bool] | None
