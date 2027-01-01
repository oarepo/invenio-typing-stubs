# Written by rpte-stubs. Put changes into stubs.toml, not here. 32d309ac1911d27c
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.params.sort import SortParam as SortParam
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class CommunitiesSortParam(SortParam):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
