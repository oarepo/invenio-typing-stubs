# Written by rpte-stubs. Put changes into stubs.toml, not here. abf500f2a09e2461
from collections.abc import Iterator
from typing import Any, type_check_only

from invenio_oaiserver.errors import OAINoRecordsMatchError as OAINoRecordsMatchError
from invenio_search import RecordsSearch as RecordsSearch, current_search_client as current_search_client
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Exists, QueryString
from werkzeug.utils import cached_property

from . import current_oaiserver as current_oaiserver

def query_string_parser(search_pattern: str) -> QueryString: ...

class OAIServerSearch(RecordsSearch):
    class Meta:
        default_filter: Exists

@type_check_only
class _Pagination(object):
    page: int
    per_page: int
    response: dict[str, Any]
    total: int
    _scroll_id: str

    def __init__(self, response: dict[str, Any]) -> None: ...
    @cached_property
    def has_next(self) -> bool: ...
    @cached_property
    def next_num(self) -> int: ...
    @property
    def items(self) -> Iterator[dict[str, Any]]: ...

def get_records(**kwargs: Any) -> _Pagination: ...
