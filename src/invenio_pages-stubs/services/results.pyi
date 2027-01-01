# Written by rpte-stubs. Put changes into stubs.toml, not here. 2b6934535a66ea22
from collections.abc import Generator
from typing import Any

from flask_sqlalchemy.pagination import QueryPagination
from invenio_pages.records.models import PageModel
from invenio_records_resources.services.records.results import RecordItem, RecordList

type _JSON = dict[str, Any]

class PageItem(RecordItem):
    _data: dict[str, Any] | None
    _record: PageModel

    @property
    def data(self) -> _JSON: ...

class PageList(RecordList):
    _page_results: QueryPagination

    @property
    def hits(self) -> Generator[_JSON, None, None]: ...
    @property
    def total(self) -> int: ...
    @property
    def _results(self) -> list[PageModel]: ...
    def to_dict(self) -> _JSON: ...
    @_results.setter
    def _results(self, value: QueryPagination) -> None: ...
