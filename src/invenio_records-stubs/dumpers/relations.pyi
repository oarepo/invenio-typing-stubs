# Written by rpte-stubs. Put changes into stubs.toml, not here. 9a101a35512be1fe
from collections.abc import Iterable
from typing import Any

from invenio_records.api import Record

from ..dictutils import dict_lookup as dict_lookup, dict_set as dict_set
from .search import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class RelationDumperExt(SearchDumperExt):
    key: str
    fields: Iterable[str] | None

    def __init__(self, key: str, fields: Iterable[str] | None = None) -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
