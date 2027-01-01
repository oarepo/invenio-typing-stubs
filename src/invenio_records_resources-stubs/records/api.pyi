# Written by rpte-stubs. Put changes into stubs.toml, not here. a15b2b7d07fafa61
from _io import BufferedReader
from collections.abc import Generator
from contextlib import contextmanager
from typing import Any, Self, overload
from uuid import UUID

from flask_sqlalchemy.model import Model
from invenio_files_rest.models import FileInstance, ObjectVersion
from invenio_records.api import Record as RecordBase
from invenio_records.dumpers import SearchDumper
from invenio_records.models import RecordMetadataBase
from invenio_records.systemfields import DictField, SystemField, SystemFieldsMixin
from invenio_records.systemfields.model import ModelField

from .transfer import TransferField

class Record(RecordBase, SystemFieldsMixin):
    send_signals: bool
    enable_jsonref: bool
    model_cls: type[Model] | None
    dumper: SearchDumper
    metadata: DictField

class FileAccess:
    _hidden: bool
    dirty: bool

    def __init__(self, hidden: bool | None = None) -> None: ...
    @property
    def hidden(self) -> bool: ...
    @hidden.setter
    def hidden(self, value: bool) -> None: ...
    @classmethod
    def from_dict(cls, access_dict: dict[str, bool]) -> Self: ...
    def dump(self) -> dict[str, bool]: ...

class FileAccessField(SystemField):
    _access_obj_class: type[FileAccess]

    def __init__(self, key: str | None = None, access_obj_class: type[FileAccess] = ...) -> None: ...
    def obj(self, instance: FileRecord) -> FileAccess: ...
    def set_obj(self, record: FileRecord, obj: dict[str, bool] | FileAccess) -> None: ...
    @overload
    def __get__(self, record: None, owner: type[FileRecord] | None = ...) -> Self: ...
    @overload
    def __get__(self, record: FileRecord, owner: type[FileRecord] | None = ...) -> FileAccess: ...
    def __set__(self, record: FileRecord, obj: dict[str, bool] | FileAccess) -> None: ...
    def pre_commit(self, record: FileRecord) -> None: ...

class FileRecord(RecordBase, SystemFieldsMixin):
    @classmethod
    def get_by_key(cls, record_id: UUID, key: str) -> Self | None: ...
    @classmethod
    def list_by_record(cls, record_id: UUID, with_deleted: bool = False) -> Generator[FileRecord, None, None]: ...
    @property
    def file(self) -> File | None: ...
    @property
    def is_readable(self) -> bool: ...
    @property
    def has_content(self) -> bool: ...
    @contextmanager
    def open_stream(self, mode: str) -> Generator[BufferedReader, None, None]: ...
    def get_stream(self, mode: str) -> BufferedReader: ...
    @property
    def record(self) -> Record: ...
    @classmethod
    def remove_all(cls, record_id: UUID) -> None: ...

    send_signals: bool
    enable_jsonref: bool
    model_cls: type[RecordMetadataBase] | None
    record_cls: type[Record] | None
    dumper: SearchDumper
    metadata: DictField
    access: FileAccessField
    key: ModelField
    object_version_id: ModelField
    object_version: ModelField
    record_id: ModelField
    _record: ModelField
    transfer: TransferField

    def __repr__(self) -> str: ...

class File:
    object_model: ObjectVersion
    file_model: FileInstance

    def __init__(self, object_model: ObjectVersion | None = None, file_model: FileInstance | None = None) -> None: ...
    @classmethod
    def from_dump(cls, data: dict[str, Any]) -> Self: ...
    def dumps(self) -> dict[str, int | str]: ...
    @property
    def ext(self) -> str: ...
    def __getattr__(self, name: str) -> Any: ...
    def __repr__(self) -> str: ...

class PersistentIdentifierWrapper:
    pid_value: str

    def __init__(self, pid_value: str) -> None: ...
