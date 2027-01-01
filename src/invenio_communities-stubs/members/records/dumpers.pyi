# Written by rpte-stubs. Put changes into stubs.toml, not here. 1be5faf44624c2e7
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers.search import SearchDumperExt

type _JSON = dict[str, Any]

class RequestTypeDumperExt(SearchDumperExt):
    key: str

    def __init__(self) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
