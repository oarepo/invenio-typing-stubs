# Written by rpte-stubs. Put changes into stubs.toml, not here. 185411b7774f4c23
from collections.abc import Iterator
from typing import Any

from flask_sqlalchemy.pagination import QueryPagination
from invenio_pages.records.models import PageModel
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList

type _JSON = dict[str, Any]

class PageItem(RecordItem):
    _data: dict[str, Any] | None
    _record: PageModel

    @property
    def data(self) -> _JSON: ...

class PageList(RecordList):
    _page_results: QueryPagination

    @property
    def hits(self) -> Iterator[_JSON]: ...
    @property
    def total(self) -> int: ...
    @property
    def _results(self) -> list[PageModel]: ...
    def to_dict(self) -> _JSON: ...
    @_results.setter
    def _results(self, value: QueryPagination) -> None: ...
