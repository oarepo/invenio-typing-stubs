# Written by rpte-stubs. Put changes into stubs.toml, not here. bfd37450dabaac13
from typing import Any

from invenio_pidstore.fetchers import FetchedPID
from opensearch_dsl.query import QueryString

def oaiid_fetcher(record_uuid: str, data: dict[str, Any]) -> FetchedPID: ...
def set_records_query_fetcher(setSpec: str) -> QueryString: ...
