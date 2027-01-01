# Written by rpte-stubs. Put changes into stubs.toml, not here. 7ac0c77061e71bb1
from collections.abc import Callable

from markupsafe import Markup

from ..proxies import current_accounts as current_accounts

def jwt_proccessor() -> dict[str, Callable[[], Markup | str]]: ...
