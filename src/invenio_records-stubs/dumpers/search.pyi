# Written by rpte-stubs. Put changes into stubs.toml, not here. e9cd584a5b0d8a1f
from collections.abc import Iterator
from datetime import datetime
from typing import Any
from uuid import UUID

from invenio_db import db as db
from invenio_records.api import Record
from invenio_records.models import RecordMetadataBase

from ..systemfields.model import ModelField as ModelField
from .base import Dumper as Dumper

type _JSON = dict[str, Any]

class SearchDumperExt:
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...

class SearchDumper(Dumper):
    _extensions: list[SearchDumperExt]
    _model_fields: dict[str, tuple[str, type[datetime | int | str | UUID]]]

    def __init__(
        self,
        extensions: list[SearchDumperExt] | None = None,
        model_fields: dict[str, tuple[str, type[datetime | int | str | UUID]]] | None = None,
    ) -> None: ...
    @staticmethod
    def _sa_type(
        model_cls: type[RecordMetadataBase], model_field_name: str
    ) -> type[bool | datetime | int | str | UUID]: ...
    @staticmethod
    def _serialize(
        value: Any, dump_type: type[bool | datetime | dict | int | str | UUID]
    ) -> bool | dict[str, Any] | int | str | None: ...
    @staticmethod
    def _deserialize(
        value: Any, dump_type: type[bool | datetime | dict | int | str | UUID]
    ) -> bool | datetime | dict[str, Any] | int | str | UUID: ...
    def _dump_model_field(
        self,
        record: Record,
        model_field_name: str,
        dump: dict[str, Any],
        dump_key: str,
        dump_type: type[bool | datetime | dict | int | str | UUID] | None,
    ) -> None: ...
    def _load_model_field(
        self,
        record_cls: type[Record],
        model_field_name: str,
        dump: dict[str, Any],
        dump_key: str,
        dump_type: type[bool | datetime | dict | int | str | UUID] | None,
    ) -> bool | datetime | dict[str, Any] | int | str | UUID | None: ...
    @staticmethod
    def _iter_modelfields(record_cls: type[Record]) -> Iterator[ModelField]: ...
    def dump(self, record: Record, data: _JSON) -> dict[str, Any]: ...
    def load(self, dump_data: dict[str, Any], record_cls: type[Record]) -> Record: ...
