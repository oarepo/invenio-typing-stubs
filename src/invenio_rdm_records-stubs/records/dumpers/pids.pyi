# Written by rpte-stubs. Put changes into stubs.toml, not here. 891c7dc303b338ac
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class PIDsDumperExt(SearchDumperExt):
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
