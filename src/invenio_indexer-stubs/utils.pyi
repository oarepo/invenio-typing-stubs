# Written by rpte-stubs. Put changes into stubs.toml, not here. fa3a0f10542faae2
from invenio_records.api import Record
from invenio_search import current_search as current_search
from invenio_search.utils import build_index_from_parts as build_index_from_parts

def schema_to_index(schema: str, index_names: list[str] | None = None) -> str | None: ...
def default_record_to_index(record: Record) -> str: ...
