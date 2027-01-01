# Written by rpte-stubs. Put changes into stubs.toml, not here. c882ec910a771385
from typing import Any

from invenio_records.api import Record

from .search import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class IndexedAtDumperExt(SearchDumperExt):
    key: str

    def __init__(self, key: str = "indexed_at") -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
