# Written by rpte-stubs. Put changes into stubs.toml, not here. 85dae1a324b73ecf
from typing import Any

from invenio_records.api import Record
from invenio_records.dictutils import dict_lookup as dict_lookup, dict_set as dict_set
from invenio_records.dumpers.search import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class RequestTypeDumperExt(SearchDumperExt):
    key: str

    def __init__(self) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
