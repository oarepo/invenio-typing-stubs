# Written by rpte-stubs. Put changes into stubs.toml, not here. 22da3b0c18fd6bde
from typing import Any

from invenio_records_permissions.generators import ConditionalGenerator, Generator, SameAs
from invenio_records_resources.records.api import Record
from opensearch_dsl.query import Query

type _Branch = _Permission | tuple[Generator, ...]
type _Permission = list[Generator] | SameAs

class IfTags(ConditionalGenerator):
    tags: list[str]

    def __init__(self, tags: list[str], then_: _Branch, else_: _Branch) -> None: ...
    def _condition(self, record: Record | None = None, **kwargs: Any) -> bool: ...
    def query_filter(self, **kwargs: Any) -> Query | None: ...
