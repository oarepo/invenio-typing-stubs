# Written by rpte-stubs. Put changes into stubs.toml, not here. a6c7bf5e4b94f186
from collections.abc import Callable

from markupsafe import Markup

def jwt_proccessor() -> dict[str, Callable[[], Markup | str]]: ...
