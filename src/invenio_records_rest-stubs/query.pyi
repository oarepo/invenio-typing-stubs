# Written by rpte-stubs. Put changes into stubs.toml, not here. cee9be0ff2d70cb8
from collections.abc import Callable

from invenio_records_rest.views import RecordsListResource
from invenio_search.api import RecordsSearch
from opensearch_dsl.query import Query
from werkzeug.datastructures.structures import MultiDict

def default_search_factory(
    self: RecordsListResource, search: RecordsSearch, query_parser: Callable[[str | None], Query] | None = None
) -> tuple[RecordsSearch, MultiDict]: ...

es_search_factory = default_search_factory
