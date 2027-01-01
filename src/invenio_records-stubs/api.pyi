# Written by rpte-stubs. Put changes into stubs.toml, not here. 428c92a14df15077
from collections.abc import Iterable, Iterator
from datetime import datetime
from typing import Any, Self
from uuid import UUID

from flask_sqlalchemy.model import Model
from invenio_db import db as db
from invenio_records.ext import _RecordsState
from invenio_records.models import RecordMetadataBase
from invenio_records.systemfields.base import SystemFieldsExt
from jsonref import JsonRef
from jsonschema._format import FormatChecker
from jsonschema.protocols import Validator

from .dictutils import clear_none as clear_none, dict_lookup as dict_lookup
from .dumpers import Dumper as Dumper
from .errors import MissingModelError as MissingModelError
from .models import RecordMetadata as RecordMetadata
from .signals import (
    after_record_delete as after_record_delete,
    after_record_insert as after_record_insert,
    after_record_revert as after_record_revert,
    after_record_update as after_record_update,
    before_record_delete as before_record_delete,
    before_record_insert as before_record_insert,
    before_record_revert as before_record_revert,
    before_record_update as before_record_update,
)

_records_state: _RecordsState

class RecordBase(dict):
    model_cls: type[Any]
    format_checker: FormatChecker | None
    validator: type[Validator] | None
    dumper: Dumper
    enable_jsonref: bool
    _extensions: list[SystemFieldsExt]
    model: Any

    def __init__(
        self, data: dict[str, Any] | None, model: Model | RecordMetadata | None = None, **kwargs: Any
    ) -> None: ...
    @property
    def id(self) -> UUID: ...
    @property
    def revision_id(self) -> int: ...
    @property
    def created(self) -> datetime: ...
    @property
    def updated(self) -> datetime: ...
    @property
    def is_deleted(self) -> bool: ...
    def validate(
        self, format_checker: FormatChecker | None = None, validator: type[Validator] | None = None, **kwargs: Any
    ) -> None: ...
    def _validate(
        self,
        format_checker: FormatChecker | None = None,
        validator: type[Validator] | None = None,
        use_model: bool = False,
    ) -> dict[str, Any]: ...
    def replace_refs(self) -> dict[str, Any] | JsonRef | Self: ...
    def clear_none(self, key: list[str] | str | None = None) -> None: ...
    def dumps(self, dumper: Dumper | None = None) -> dict[str, Any]: ...
    @classmethod
    def loads(cls, data: dict[str, Any], loader: Dumper | None = None) -> Self: ...

class Record(RecordBase):
    send_signals: bool

    @classmethod
    def create(cls, data: dict[str, Any], id_: UUID | None = None, **kwargs: Any) -> Self: ...
    @classmethod
    def get_record(cls, id_: str | UUID, with_deleted: bool = False) -> Self: ...
    @classmethod
    def get_records(cls, ids: Iterable[str | UUID], with_deleted: bool = False) -> list[Record]: ...
    def patch(self, patch: list[dict[str, Any]]) -> Self: ...
    def commit(
        self, format_checker: FormatChecker | None = None, validator: type[Validator] | None = None, **kwargs: Any
    ) -> Self: ...
    def delete(self, force: bool = False) -> Self: ...
    def undelete(self) -> Self: ...
    def revert(self, revision_id: int) -> Self: ...
    @property
    def revisions(self) -> RevisionsIterator: ...

class RecordRevision(RecordBase):
    def __init__(self, model: Model) -> None: ...

class RevisionsIterator(object):
    _it: Iterator[Model] | None
    model: Model | RecordMetadata

    def __init__(self, model: RecordMetadataBase) -> None: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Self: ...
    def __next__(self) -> RecordRevision: ...
    def __getitem__(self, revision_id: int) -> RecordRevision: ...
    def __contains__(self, revision_id: int) -> bool: ...
    def __reversed__(self) -> Iterator[RecordRevision]: ...
