# Written by rpte-stubs. Put changes into stubs.toml, not here. 185df1e494e103f3
from typing import Any

from flask_principal import Identity
from invenio_search.api import RecordsSearchV2

from ..queryparser import QueryParser as QueryParser, SuggestQueryParser as SuggestQueryParser
from .base import ParamInterpreter

type _JSON = dict[str, Any]

class QueryStrParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
