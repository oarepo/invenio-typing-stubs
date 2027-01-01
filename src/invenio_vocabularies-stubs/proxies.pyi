# Written by rpte-stubs. Put changes into stubs.toml, not here. a75f58a52f848232
from werkzeug.local import LocalProxy

def _ext_proxy(attr: str) -> LocalProxy: ...

current_service: LocalProxy
current_resource: LocalProxy
