# Written by rpte-stubs. Put changes into stubs.toml, not here. ffd22ce1c4e1d054
from typing import Any

from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt

type _JSON = dict[str, Any]

SPLITCHAR: str

class CombinedSubjectsDumperExt(SearchDumperExt):
    _splitchar: str

    def __init__(self, splitchar: str = ...) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> dict[str, Any]: ...
