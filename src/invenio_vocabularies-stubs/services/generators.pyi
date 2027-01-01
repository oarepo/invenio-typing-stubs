# Written by rpte-stubs. Put changes into stubs.toml, not here. 1deeaeec1a0dad07
from collections.abc import Iterable
from typing import Any

from invenio_access import any_user as any_user, authenticated_user as authenticated_user
from invenio_records_permissions.generators import ConditionalGenerator as ConditionalGenerator, Generator
from invenio_records_resources.records.api import Record
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

type _Branch = Iterable[Generator]

class IfTags(ConditionalGenerator):
    tags: list[str]

    def __init__(self, tags: list[str], then_: _Branch, else_: _Branch) -> None: ...
    def _condition(self, record: Record | None = None, **kwargs: Any) -> bool: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...
