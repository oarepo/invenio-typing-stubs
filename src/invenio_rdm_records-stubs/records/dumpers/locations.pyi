# Written by rpte-stubs. Put changes into stubs.toml, not here. 7b7ad703446e7082
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class LocationsDumper(SearchDumperExt):
    def dump(self, record: Record, data: _JSON) -> dict[str, Any] | None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
