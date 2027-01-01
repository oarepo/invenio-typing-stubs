# Written by rpte-stubs. Put changes into stubs.toml, not here. f9c5611f71b22120
from typing import Any

from flask_principal import Identity
from invenio_i18n import gettext as _
from invenio_search.api import RecordsSearchV2

from ...errors import QuerystringValidationError as QuerystringValidationError
from ..queryparser import QueryParser as QueryParser, SuggestQueryParser as SuggestQueryParser
from .base import ParamInterpreter as ParamInterpreter

type _JSON = dict[str, Any]

class QueryStrParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
