# Written by rpte-stubs. Put changes into stubs.toml, not here. df3a435ce1597288
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt

type _JSON = dict[str, Any]

class FeaturedDumperExt(SearchDumperExt):
    key: str

    def __init__(self, key: str = "featured") -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
