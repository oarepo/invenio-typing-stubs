# Written by rpte-stubs. Put changes into stubs.toml, not here. 214c2fa9d7115eaa
from typing import type_check_only

from invenio_records.systemfields import SystemField as SystemField
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl
from opensearch_dsl.index import Index

@type_check_only
class _RecordIndex(Index):
    search_alias: str | list[str] | tuple[str, ...]

class IndexField(SystemField):
    _index: _RecordIndex

    def __init__(
        self, index_or_alias: Index | str, search_alias: str | list[str] | tuple[str, ...] | None = None
    ) -> None: ...
    def __get__(self, record: object, owner: type | None = None) -> _RecordIndex: ...
