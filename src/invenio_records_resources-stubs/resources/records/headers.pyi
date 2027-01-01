# Written by rpte-stubs. Put changes into stubs.toml, not here. 5a2e1e8d1a7cbbb6
from typing import Any

from flask_resources import resource_requestctx as resource_requestctx

type _JSON = dict[str, Any]

def etag_headers(obj_or_list: _JSON | list[_JSON], code: int, many: bool = False) -> dict[str, str]: ...
