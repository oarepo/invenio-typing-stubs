# Written by rpte-stubs. Put changes into stubs.toml, not here. f312106bbd1b9477
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.config import SearchOptions
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class ParamInterpreter:
    config: type[SearchOptions]

    def __init__(self, config: type[SearchOptions]) -> None: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
