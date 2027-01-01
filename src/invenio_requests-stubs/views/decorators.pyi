# Written by rpte-stubs. Put changes into stubs.toml, not here. d0bae874f677d49c
from collections.abc import Callable

from werkzeug.wrappers.response import Response

def pass_request(
    expand: bool = False,
) -> Callable[[Callable[..., str | Response | None]], Callable[..., str | Response | None]]: ...
