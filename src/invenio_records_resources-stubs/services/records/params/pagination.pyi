# Written by rpte-stubs. Put changes into stubs.toml, not here. 3d64b9832f75d0da
from typing import Any

from flask_principal import Identity
from invenio_search.api import RecordsSearchV2

from .base import ParamInterpreter

type _JSON = dict[str, Any]

class PaginationParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
