# Written by rpte-stubs. Put changes into stubs.toml, not here. 8bbc6899b68f0bb0
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.params import ParamInterpreter
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class StatusParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class IncludeDeletedCommunitiesParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
