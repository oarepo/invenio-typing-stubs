# Written by rpte-stubs. Put changes into stubs.toml, not here. 1946076514e2ed7a
from time import struct_time
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt

type _JSON = dict[str, Any]

def _format_date(date: struct_time) -> str: ...

class EDTFDumperExt(SearchDumperExt):
    keys: list[str]
    key: str
    range_key: str

    def __init__(self, field: str) -> None: ...
    def dump(self, record: Record, data: _JSON) -> dict[str, Any] | None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> dict[str, Any] | None: ...

class EDTFListDumperExt(SearchDumperExt):
    keys: list[str]
    key: str
    range_key: str

    def __init__(self, list_field: str, key: str) -> None: ...
    def dump(self, record: Record, data: _JSON) -> dict[str, Any] | None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> dict[str, Any] | None: ...
