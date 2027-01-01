# Written by rpte-stubs. Put changes into stubs.toml, not here. 308ed91dab6d3f43
from collections.abc import Callable

from flask.wrappers import Response

def pass_community(
    serialize: bool,
) -> Callable[
    [Callable[..., str | Response | tuple[str, int, dict[str, str]]]],
    Callable[..., str | Response | tuple[str, int, dict[str, str]]],
]: ...
def warn_deprecation(deprecated_route: str, new_route: str) -> Callable[[Callable[..., str]], Callable[..., str]]: ...
