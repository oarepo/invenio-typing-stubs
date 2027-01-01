# Written by rpte-stubs. Put changes into stubs.toml, not here. 61b3c10db4235218
from typing import Any, Self, overload

from invenio_records.models import RecordMetadataBase

from ..dictutils import dict_lookup as dict_lookup
from .base import SystemField as SystemField

class ConstantField(SystemField):
    value: Any

    def __init__(self, key: str | None = None, value: Any = "") -> None: ...
    def pre_init(self, record: Any, data: Any, model: RecordMetadataBase | None = None, **kwargs: Any) -> None: ...
    def post_undelete(self, record: Any) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> Any: ...
