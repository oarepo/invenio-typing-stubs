# Written by rpte-stubs. Put changes into stubs.toml, not here. 6d2098d13fd6410a
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.params.sort import SortParam
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class VerifiedRecordsSortParam(SortParam):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
