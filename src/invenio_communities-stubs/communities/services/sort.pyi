# Written by rpte-stubs. Put changes into stubs.toml, not here. bc3d8e39e3541159
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.params.sort import SortParam
from invenio_search.api import RecordsSearchV2

type _JSON = dict[str, Any]

class CommunitiesSortParam(SortParam):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
