# Written by rpte-stubs. Put changes into stubs.toml, not here. 4b68c376b76582db
import sys
from _io import BytesIO, _IOBase
from collections.abc import Callable
from datetime import datetime
from io import IOBase
from re import Pattern
from typing import Any, BinaryIO, Self
from uuid import UUID

from flask.wrappers import Response
from flask_sqlalchemy.query import Query
from invenio_db import db as db
from invenio_files_rest.limiters import FileSizeLimit
from invenio_files_rest.storage.pyfs import PyFSFileStorage
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import validates
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.sql.ddl import DDL
from sqlalchemy.sql.schema import UniqueConstraint

from .errors import (
    BucketLockedError as BucketLockedError,
    FileInstanceAlreadySetError as FileInstanceAlreadySetError,
    FileInstanceUnreadableError as FileInstanceUnreadableError,
    FileSizeError as FileSizeError,
    InvalidKeyError as InvalidKeyError,
    InvalidOperationError as InvalidOperationError,
    MultipartAlreadyCompleted as MultipartAlreadyCompleted,
    MultipartInvalidChunkSize as MultipartInvalidChunkSize,
    MultipartInvalidPartNumber as MultipartInvalidPartNumber,
    MultipartInvalidSize as MultipartInvalidSize,
    MultipartMissingParts as MultipartMissingParts,
    MultipartNotCompleted as MultipartNotCompleted,
)
from .proxies import current_files_rest as current_files_rest
from .utils import guess_mimetype as guess_mimetype

type _JSON = dict[str, Any]

slug_pattern: Pattern

def validate_key(key: str) -> str: ...
def as_bucket(value: Bucket) -> Bucket: ...
def as_bucket_id(value: UUID) -> UUID: ...
def as_object_version(value: ObjectVersion | UUID) -> ObjectVersion | None: ...
def as_object_version_id(value: ObjectVersion | UUID) -> UUID: ...
def update_bucket_size(f: Callable[..., ObjectVersion]) -> Callable[..., ObjectVersion]: ...
def ensure_state(
    default_getter: Callable[[Bucket | FileInstance | MultipartObject | ObjectVersion], bool],
    exc_class: type[Exception],
    default_msg: list[BucketError | ObjectVersionError] | str | None = None,
) -> Callable[
    ...,
    Callable[
        [
            Callable[
                ...,
                Response
                | None
                | tuple[int, str]
                | Bucket
                | ObjectVersion
                | MultipartObject
                | Part
                | tuple[Bucket, list[tuple[str, ObjectVersion | str]]],
            ]
        ],
        Callable[
            ...,
            Response
            | None
            | tuple[int, str]
            | Bucket
            | ObjectVersion
            | MultipartObject
            | Part
            | tuple[Bucket, list[tuple[str, ObjectVersion | str]]],
        ],
    ],
]: ...

class BucketError(object):
    res: dict[str, str]

    def __init__(self, message: str) -> None: ...
    def to_dict(self) -> _JSON: ...

class ObjectVersionError(object):
    res: dict[str, str]

    def __init__(self, message: str) -> None: ...
    def to_dict(self) -> _JSON: ...

ensure_readable: Callable[..., Callable[[Callable[..., Response | None]], Callable[..., Response | None]]]
ensure_writable: Callable[..., Callable[[Callable[..., tuple[int, str] | None]], Callable[..., tuple[int, str] | None]]]
ensure_completed: Callable[..., Callable[[Callable[..., ObjectVersion]], Callable[..., ObjectVersion]]]
ensure_uncompleted: Callable[
    ..., Callable[[Callable[..., MultipartObject | Part]], Callable[..., MultipartObject | Part]]
]
ensure_not_deleted: Callable[
    ...,
    Callable[
        [Callable[..., Bucket | ObjectVersion | tuple[Bucket, list[tuple[str, ObjectVersion | str]]]]],
        Callable[..., Bucket | ObjectVersion | tuple[Bucket, list[tuple[str, ObjectVersion | str]]]],
    ],
]
ensure_unlocked: Callable[..., Callable[[Callable[..., Bucket | ObjectVersion]], Callable[..., Bucket | ObjectVersion]]]
ensure_no_file: Callable[..., Callable[[Callable[..., ObjectVersion]], Callable[..., ObjectVersion]]]
ensure_is_previous_version: Callable[..., Callable[[Callable[..., ObjectVersion]], Callable[..., ObjectVersion]]]

class Location(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[int]
    name: InstrumentedAttribute[str]
    uri: InstrumentedAttribute[str]
    default: InstrumentedAttribute[bool]

    @validates("name")
    def validate_name(self, key: str, name: str) -> str: ...
    @classmethod
    def get_by_name(cls, name: str) -> Location | None: ...
    @classmethod
    def get_default(cls) -> Location | None: ...
    @classmethod
    def all(cls) -> list[Location]: ...
    def __repr__(self) -> str: ...

class Bucket(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    default_location: InstrumentedAttribute[int]
    default_storage_class: InstrumentedAttribute[str]
    size: InstrumentedAttribute[int]
    quota_size: InstrumentedAttribute[int | None]
    max_file_size: InstrumentedAttribute[int | None]
    locked: InstrumentedAttribute[bool]
    deleted: InstrumentedAttribute[bool]
    location: InstrumentedAttribute[Location]

    def __repr__(self) -> str: ...
    @property
    def quota_left(self) -> int | None: ...
    @property
    def size_limit(self) -> FileSizeLimit | None: ...
    @validates("default_storage_class")
    def validate_storage_class(self, key: str, default_storage_class: str) -> str: ...
    def snapshot(self, lock: bool = False) -> Bucket: ...
    def sync(
        self, bucket: Bucket, delete_extras: bool = False
    ) -> tuple[Bucket, list[tuple[str, ObjectVersion | str]]]: ...
    def get_tags(self) -> dict[str, str]: ...
    @classmethod
    def create(
        cls, location: Location | str | None = None, storage_class: str | None = None, **kwargs: Any
    ) -> Bucket: ...
    @classmethod
    def get(cls, bucket_id: str) -> Bucket: ...
    @classmethod
    def all(cls) -> Query: ...
    @classmethod
    def delete(cls, bucket_id: UUID) -> bool: ...
    def remove(self) -> Self: ...

class BucketTag(db.Model):
    __tablename__: str
    bucket_id: InstrumentedAttribute[UUID]
    key: InstrumentedAttribute[str]
    value: InstrumentedAttribute[str]
    bucket: InstrumentedAttribute[Bucket]

    @classmethod
    def get(cls, bucket: Bucket | UUID, key: str) -> BucketTag | None: ...
    @classmethod
    def create(cls, bucket: Bucket, key: str, value: str) -> BucketTag: ...
    @classmethod
    def create_or_update(cls, bucket: Bucket, key: str, value: str) -> BucketTag: ...
    @classmethod
    def get_value(cls, bucket: Bucket | UUID, key: str) -> str | None: ...
    @classmethod
    def delete(cls, bucket: Bucket, key: str) -> None: ...

class FileInstance(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[str | UUID]
    uri: InstrumentedAttribute[str | None]
    storage_class: InstrumentedAttribute[str | None]
    size: InstrumentedAttribute[int | None]
    checksum: InstrumentedAttribute[str | None]
    readable: InstrumentedAttribute[bool]
    writable: InstrumentedAttribute[bool]
    last_check_at: InstrumentedAttribute[datetime | None]
    last_check: InstrumentedAttribute[bool | None]

    @validates("uri")
    def validate_uri(self, key: str, uri: str) -> str: ...
    @validates("checksum")
    def validate_checksum(self, key: str, checksum: str | None) -> str | None: ...
    @classmethod
    def get(cls, file_id: UUID) -> FileInstance: ...
    @classmethod
    def get_by_uri(cls, uri: str) -> FileInstance | None: ...
    @classmethod
    def create(cls) -> FileInstance: ...
    def delete(self) -> Self: ...
    def storage(self, **kwargs: Any) -> PyFSFileStorage: ...
    def update_checksum(
        self,
        progress_callback: Callable[[int, int], object] | None = None,
        chunk_size: int | None = None,
        checksum_kwargs: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def clear_last_check(self) -> Self: ...
    def verify_checksum(
        self,
        progress_callback: Callable[[int, int], object] | None = None,
        chunk_size: int | None = None,
        throws: bool = True,
        checksum_kwargs: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> bool: ...
    def init_contents(self, size: int = 0, **kwargs: Any) -> None: ...
    def update_contents(
        self,
        stream: _IOBase,
        seek: int = 0,
        size: int | None = None,
        chunk_size: int | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
        **kwargs: Any,
    ) -> tuple[int, str]: ...
    def set_contents(
        self,
        stream: _IOBase,
        chunk_size: int | None = None,
        size: int | None = None,
        size_limit: FileSizeLimit | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def copy_contents(
        self,
        fileinstance: FileInstance,
        progress_callback: Callable[[int, int], object] | None = None,
        chunk_size: int | None = None,
        **kwargs: Any,
    ) -> None: ...
    def send_file(
        self,
        filename: str,
        restricted: bool = True,
        mimetype: str | None = None,
        trusted: bool = False,
        chunk_size: int | None = None,
        as_attachment: bool = False,
        **kwargs: Any,
    ) -> Response: ...
    def set_uri(
        self,
        uri: str,
        size: int,
        checksum: str | None,
        readable: bool = True,
        writable: bool = False,
        storage_class: str | None = None,
    ) -> Self: ...

class ObjectVersion(db.Model, db.Timestamp):
    __tablename__: str
    version_id: InstrumentedAttribute[str | UUID]
    key: InstrumentedAttribute[str]
    bucket_id: InstrumentedAttribute[UUID | None]
    file_id: InstrumentedAttribute[str | UUID | None]
    _mimetype: InstrumentedAttribute[str | None]
    is_head: InstrumentedAttribute[bool]
    bucket: InstrumentedAttribute[Bucket]
    file: InstrumentedAttribute[FileInstance | None]
    __table_args__: tuple[UniqueConstraint]

    @validates("key")
    def validate_key(self, key: str, key_: str) -> str: ...
    def __unicode__(self) -> str: ...

    if sys.version_info[0] >= 3:
        def __repr__(self) -> str: ...
    else:
        def __repr__(self) -> str: ...

    @hybrid_property
    def mimetype(self) -> InstrumentedAttribute | str: ...
    @mimetype.setter
    def mimetype(self, value: str | None) -> None: ...
    @property
    def basename(self) -> str: ...
    @property
    def deleted(self) -> bool: ...
    def set_contents(
        self,
        stream: _IOBase,
        chunk_size: int | None = None,
        size: int | None = None,
        size_limit: FileSizeLimit | None = None,
        progress_callback: Callable[[int, int], object] | None = None,
    ) -> Self: ...
    def set_location(self, uri: str, size: int, checksum: str, storage_class: str | None = None) -> Self: ...
    def set_file(self, fileinstance: FileInstance) -> Self: ...
    def send_file(self, restricted: bool = True, trusted: bool = False, **kwargs: Any) -> Response: ...
    def restore(self) -> ObjectVersion: ...
    def copy(self, bucket: Bucket | None = None, key: str | None = None) -> ObjectVersion: ...
    @classmethod
    def copy_from(
        cls, bucket_id: UUID, destination_bucket_id: UUID
    ) -> list[dict[str, bool | datetime | str | UUID | None]]: ...
    def remove(self) -> Self: ...
    @classmethod
    def create(
        cls,
        bucket: Bucket | UUID | str,
        key: str,
        _file_id: UUID | str | None = None,
        stream: IOBase | BinaryIO | None = None,
        mimetype: str | None = None,
        version_id: str | UUID | None = None,
        **kwargs: Any,
    ) -> ObjectVersion: ...
    @classmethod
    def get(cls, bucket: UUID, key: str, version_id: UUID | None = None) -> ObjectVersion: ...
    @classmethod
    def get_versions(cls, bucket: Bucket, key: str, desc: bool = True) -> Query: ...
    @classmethod
    def delete(cls, bucket: Bucket, key: str) -> ObjectVersion: ...
    @classmethod
    def get_by_bucket(cls, bucket: Bucket, versions: bool = False, with_deleted: bool = False) -> Query: ...
    @classmethod
    def relink_all(cls, old_file: FileInstance, new_file: FileInstance) -> None: ...
    def get_tags(self) -> dict[str, str]: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    @classmethod
    def ix_uq_partial_files_object_is_head_dll(cls) -> DDL: ...

class ObjectVersionTag(db.Model):
    __tablename__: str
    version_id: InstrumentedAttribute[UUID]
    key: InstrumentedAttribute[str]
    value: InstrumentedAttribute[str]
    object_version: InstrumentedAttribute[ObjectVersion]

    def copy(self, object_version: ObjectVersion | UUID | None = None, key: str | None = None) -> ObjectVersionTag: ...
    @classmethod
    def get(cls, object_version: ObjectVersion | UUID, key: str) -> ObjectVersionTag | None: ...
    @classmethod
    def create(cls, object_version: ObjectVersion | UUID, key: str, value: str) -> ObjectVersionTag: ...
    @classmethod
    def create_or_update(cls, object_version: ObjectVersion | UUID, key: str, value: str) -> ObjectVersionTag: ...
    @classmethod
    def get_value(cls, object_version: ObjectVersion | UUID, key: str) -> str | None: ...
    @classmethod
    def delete(cls, object_version: ObjectVersion, key: str | None = None) -> None: ...

class MultipartObject(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[UniqueConstraint]
    upload_id: InstrumentedAttribute[UUID]
    bucket_id: InstrumentedAttribute[UUID | None]
    key: InstrumentedAttribute[str | None]
    file_id: InstrumentedAttribute[UUID]
    chunk_size: InstrumentedAttribute[int | None]
    size: InstrumentedAttribute[int | None]
    completed: InstrumentedAttribute[bool]
    bucket: InstrumentedAttribute[Bucket | None]
    file: InstrumentedAttribute[FileInstance]

    def __repr__(self) -> str: ...
    @property
    def last_part_number(self) -> int: ...
    @property
    def last_part_size(self) -> int: ...
    @validates("key")
    def validate_key(self, key: str, key_: str) -> str: ...
    @staticmethod
    def is_valid_chunksize(chunk_size: int) -> bool: ...
    @staticmethod
    def is_valid_size(size: int, chunk_size: int) -> bool: ...
    def expected_part_size(self, part_number: int) -> int: ...
    def complete(self) -> Self: ...
    def merge_parts(self, version_id: str | UUID | None = None, **kwargs: Any) -> ObjectVersion: ...
    def delete(self) -> None: ...
    @classmethod
    def create(cls, bucket: Bucket, key: str, size: int, chunk_size: int) -> MultipartObject: ...
    @classmethod
    def get(cls, bucket: Bucket, key: str, upload_id: UUID, with_completed: bool = False) -> MultipartObject | None: ...
    @classmethod
    def query_expired(cls, dt: datetime, bucket: Bucket | UUID | None = None) -> Query: ...
    @classmethod
    def query_by_bucket(cls, bucket: Bucket) -> Query: ...

class Part(db.Model, db.Timestamp):
    __tablename__: str
    upload_id: InstrumentedAttribute[UUID]
    part_number: InstrumentedAttribute[int]
    checksum: InstrumentedAttribute[str | None]
    multipart: InstrumentedAttribute[MultipartObject]

    @property
    def start_byte(self) -> int: ...
    @property
    def end_byte(self) -> int: ...
    @property
    def part_size(self) -> int: ...
    @classmethod
    def create(cls, mp: MultipartObject, part_number: int, stream: BytesIO | None = None, **kwargs: Any) -> Part: ...
    @classmethod
    def get_or_none(cls, mp: MultipartObject, part_number: int) -> Part | None: ...
    @classmethod
    def get_or_create(cls, mp: MultipartObject, part_number: int) -> Part: ...
    @classmethod
    def delete(cls, mp: MultipartObject, part_number: int) -> int: ...
    @classmethod
    def query_by_multipart(cls, multipart: MultipartObject) -> Query: ...
    @classmethod
    def count(cls, mp: MultipartObject) -> int: ...
    def set_contents(self, stream: _IOBase, progress_callback: Callable[[int, int], object] | None = None) -> Self: ...

__all__ = (
    "Bucket",
    "BucketTag",
    "FileInstance",
    "Location",
    "MultipartObject",
    "ObjectVersion",
    "ObjectVersionTag",
    "Part",
)
