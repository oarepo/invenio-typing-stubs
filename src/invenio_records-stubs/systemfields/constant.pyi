# Written by rpte-stubs. Put changes into stubs.toml, not here. c242b7ae24ea6f1b
from typing import Any, Self, overload

from flask_sqlalchemy.model import Model
from invenio_records.api import Record

from .base import SystemField

class ConstantField(SystemField):
    value: Any

    def __init__(self, key: str | None = None, value: Any = "") -> None: ...
    def pre_init(self, record: Record, data: Any, model: Model | None = None, **kwargs: Any) -> None: ...
    def post_undelete(self, record: Record) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> Any: ...
