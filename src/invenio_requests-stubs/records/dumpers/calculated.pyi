# Written by rpte-stubs. Put changes into stubs.toml, not here. af2ddd276d57415f
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class CalculatedFieldDumperExt(SearchDumperExt):
    field: str
    property: str

    def __init__(self, field: str, prop: str | None = None) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
