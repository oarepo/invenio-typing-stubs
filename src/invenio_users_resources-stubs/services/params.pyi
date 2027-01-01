# Written by rpte-stubs. Put changes into stubs.toml, not here. 52e3ed458a22d6f6
from typing import Any

from flask_principal import Identity
from invenio_records_resources.pagination import Pagination as Pagination
from invenio_records_resources.services.records.params import ParamInterpreter as ParamInterpreter
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class FixedPagination(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
