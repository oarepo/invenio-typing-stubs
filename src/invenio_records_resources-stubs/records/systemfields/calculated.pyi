# Written by rpte-stubs. Put changes into stubs.toml, not here. 1d668068d490c8c9
import abc
from datetime import datetime
from typing import Any, Self, overload

from invenio_records.dumpers.search import SearchDumper
from invenio_records.systemfields import SystemField
from invenio_records_resources.records.api import Record

class CalculatedField(SystemField, abc.ABC):
    _use_cache: bool

    def __init__(self, key: str | None = None, use_cache: bool = False) -> None: ...
    def obj(
        self, instance: Record
    ) -> bool | datetime | dict[str, bool | int | str | None] | Record | list[str] | str | None: ...
    @overload
    def __get__(self, record: None, owner: type[Record] | None = ...) -> Self: ...
    @overload
    def __get__(
        self, record: Record, owner: type[Record] | None = ...
    ) -> bool | datetime | dict[str, bool | int | str | None] | Record | str | None: ...
    def __set__(
        self,
        record: Record,
        value: bool | datetime | dict[str, bool | int | str | None] | Record | list[str] | str | None,
    ) -> None: ...
    @abc.abstractmethod
    def calculate(
        self, record: Record
    ) -> bool | datetime | dict[str, bool | int | str | None] | Record | list[str] | str | None: ...

class CalculatedIndexedField(CalculatedField):
    _index: bool

    def __init__(self, key: str | None = None, use_cache: bool = False, index: bool = False) -> None: ...
    def pre_dump(self, record: Record, data: Any, dumper: SearchDumper | None = None) -> None: ...
    def post_load(self, record: Record, data: Any, loader: SearchDumper | None = None) -> None: ...
