# Written by rpte-stubs. Put changes into stubs.toml, not here. a5334ea936fa8f66
from typing import Any

type _JSON = dict[str, Any]

def etag_headers(obj_or_list: _JSON | list[_JSON], code: int, many: bool = False) -> dict[str, str]: ...
