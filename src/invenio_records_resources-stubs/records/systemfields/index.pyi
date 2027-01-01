# Written by rpte-stubs. Put changes into stubs.toml, not here. e0823cc9a88bf207
from invenio_records.systemfields import SystemField
from opensearch_dsl.index import Index

class IndexField(SystemField):
    _index: Index

    def __init__(self, index_or_alias: str, search_alias: str | list[str] | tuple[str, ...] | None = None) -> None: ...
    def __get__(self, record: object, owner: type | None = None) -> Index: ...
