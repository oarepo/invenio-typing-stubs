# Written by rpte-stubs. Put changes into stubs.toml, not here. e714d5b57161b8d6
from collections.abc import Callable

from invenio_indexer.registry import IndexerRegistry
from invenio_records.api import Record

def _get_current_record_to_index() -> Callable[[Record], str]: ...

current_record_to_index: Callable[[Record], str]
current_indexer_registry: IndexerRegistry
