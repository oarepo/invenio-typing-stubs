# Written by rpte-stubs. Put changes into stubs.toml, not here. a06a5bc7c0643ff4
from typing import Any, Self, overload

from invenio_records.api import Record

from ..dictutils import clear_none as clear_none, dict_lookup as dict_lookup
from .base import SystemField as SystemField

class DictField(SystemField):
    clear_none: bool
    create_if_missing: bool

    def __init__(self, key: str | None = None, clear_none: bool = False, create_if_missing: bool = True) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> Any: ...
    def __set__(self, record: Record, value: dict[str, Any] | str) -> None: ...
