# Written by rpte-stubs. Put changes into stubs.toml, not here. 480ea5c02c4fac02
from collections.abc import Iterable, Iterator
from typing import Any

from _typeshed import Incomplete
from invenio_checks.models import CheckConfig
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList

type _JSON = dict[str, Any]

class Item(RecordItem):
    _record: Any

    @property
    def id(self) -> str: ...

class List(RecordList):
    @property
    def items(self) -> list[CheckConfig] | Iterable[Incomplete]: ...
    @property
    def total(self) -> int | None: ...
    @property
    def aggregations(self) -> dict[str, dict[str, Any]] | None: ...
    @property
    def hits(self) -> Iterator[_JSON]: ...
