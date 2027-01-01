# Written by rpte-stubs. Put changes into stubs.toml, not here. 242b75276363b712
from collections.abc import Callable

from flask.wrappers import Response

def can_extra_signup(f: Callable[..., Response | str]) -> Callable[..., Response | str]: ...
