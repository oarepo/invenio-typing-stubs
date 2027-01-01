# Written by rpte-stubs. Put changes into stubs.toml, not here. 9087fad4e210f723
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class EmailFieldDumperExt(SearchDumperExt):
    field: str
    hidden_field: str

    def __init__(self, field: str) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
