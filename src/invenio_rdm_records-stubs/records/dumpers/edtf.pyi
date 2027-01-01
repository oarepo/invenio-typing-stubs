# Written by rpte-stubs. Put changes into stubs.toml, not here. 55bd45c38c50a3ca
from time import struct_time
from typing import Any

from invenio_records.api import Record
from invenio_records.dictutils import dict_lookup as dict_lookup, parse_lookup_key as parse_lookup_key
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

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
