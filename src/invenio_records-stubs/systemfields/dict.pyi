# Written by rpte-stubs. Put changes into stubs.toml, not here. 11961ba511497166
from typing import Any, Self, overload

from invenio_records.api import Record

from ..dictutils import clear_none
from .base import SystemField

class DictField(SystemField):
    clear_none: bool
    create_if_missing: bool

    def __init__(self, key: str | None = None, clear_none: bool = False, create_if_missing: bool = True) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> Any: ...
    def __set__(self, record: Record, value: dict[str, Any] | str) -> None: ...
