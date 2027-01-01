# Written by rpte-stubs. Put changes into stubs.toml, not here. fad5f5b138a309ee
from typing import Any

from invenio_pidstore.errors import PersistentIdentifierError as PersistentIdentifierError
from invenio_pidstore.fetchers import FetchedPID as FetchedPID
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import QueryString

from .models import OAISet as OAISet
from .provider import OAIIDProvider as OAIIDProvider
from .query import query_string_parser as query_string_parser

def oaiid_fetcher(record_uuid: str, data: dict[str, Any]) -> FetchedPID: ...
def set_records_query_fetcher(setSpec: str) -> QueryString: ...
