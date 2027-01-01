# Written by rpte-stubs. Put changes into stubs.toml, not here. 951d7769bc0818e2
from typing import Any

from invenio_records.api import Record
from invenio_records.dictutils import dict_lookup as dict_lookup, parse_lookup_key as parse_lookup_key
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

from ..stats import Statistics as Statistics

type _JSON = dict[str, Any]

class StatisticsDumperExt(SearchDumperExt):
    keys: list[str]
    key: str

    def __init__(self, target_field: str) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
