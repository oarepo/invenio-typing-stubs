# Written by rpte-stubs. Put changes into stubs.toml, not here. e81440e262517cb6
from typing import Any
from uuid import UUID

from flask_sqlalchemy.model import Model
from invenio_records.api import Record

from .relations import RelationBase
from .results import RelationResult

class ModelRelationResult(RelationResult):
    def _lookup_id(self) -> int | str | UUID | None: ...
    def validate(self) -> bool: ...
    def dereference(self, keys: list[str] | None = None, attrs: list[str] | None = None) -> dict[str, Any] | None: ...
    def clean(self, keys: list[str] | None = None, attrs: list[str] | None = None) -> None: ...

class ModelRelation(RelationBase):
    result_cls: type[ModelRelationResult]
    _record_cls: type[Record]
    _model_field_name: str

    def __init__(
        self,
        record_cls: type[Record],
        model_field_name: str,
        key: str,
        keys: list[str] | None = None,
        attrs: list[str] | None = None,
    ) -> None: ...
    def resolve(self, id_: str) -> Record: ...
    def parse_value(self, value: Model | Record) -> UUID: ...
    def set_value(self, record: Record, value: Model | Record) -> None: ...
    def get_value(self, record: Record) -> ModelRelationResult: ...
    def clear_value(self, record: Record) -> None: ...
