# Written by rpte-stubs. Put changes into stubs.toml, not here. 9fab25922beb4596
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt

type _JSON = dict[str, Any]

class GrantTokensDumperExt(SearchDumperExt):
    keys: list[str]
    key: str

    def __init__(self, target_field: str) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
