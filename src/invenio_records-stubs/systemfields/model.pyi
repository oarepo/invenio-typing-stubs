# Written by rpte-stubs. Put changes into stubs.toml, not here. 44e048ec78f1d7d5
from datetime import datetime
from typing import Any, Self, overload
from uuid import UUID

from _typeshed import Incomplete
from flask_sqlalchemy.model import Model
from invenio_records.api import Record

from .base import SystemField

class ModelField(SystemField):
    dump: bool

    def __init__(
        self,
        model_field_name: str | None = None,
        dump: bool = True,
        dump_key: str | None = None,
        dump_type: type[bool | datetime | dict | int | str | UUID] | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def model_field_name(self) -> str: ...
    @property
    def dump_key(self) -> str: ...
    @property
    def dump_type(self) -> type[bool | datetime | dict | int | str] | None: ...
    def _set(self, model: Model, value: bool | datetime | Model | int | str | UUID | None) -> None: ...
    @overload
    def __get__(self, record: None, owner: type | None = None) -> Self: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> Any: ...
    def __set__(self, instance: Record, value: bool | Model | int | str | UUID | None) -> None: ...
    def post_init(
        self,
        record: Record,
        data: Any,
        model: Model | None = None,
        field_data: dict[str, Any] | bool | datetime | Model | int | str | type[Incomplete] | UUID | None = None,
    ) -> None: ...
