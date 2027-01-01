# Written by rpte-stubs. Put changes into stubs.toml, not here. 910ed0f07a855bcd
from collections.abc import Generator
from typing import Any, type_check_only

from invenio_search import RecordsSearch
from opensearch_dsl.query import Exists, QueryString
from werkzeug.utils import cached_property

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
    def items(self) -> Generator[dict[str, Any], None, None]: ...

def get_records(**kwargs: Any) -> _Pagination: ...
