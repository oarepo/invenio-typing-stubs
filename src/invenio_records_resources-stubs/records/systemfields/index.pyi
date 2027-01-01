# Written by rpte-stubs. Put changes into stubs.toml, not here. 296f1f2cb1ae1066
from invenio_records.systemfields import SystemField as SystemField
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl
from opensearch_dsl.index import Index

class IndexField(SystemField):
    _index: Index

    def __init__(self, index_or_alias: str, search_alias: str | list[str] | tuple[str, ...] | None = None) -> None: ...
    def __get__(self, record: object, owner: type | None = None) -> Index: ...
